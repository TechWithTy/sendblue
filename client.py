"""Async Sendblue API client implementation.

This module provides an async client for interacting with the Sendblue API,
including retries, error handling, and optional typed response parsing.
"""
from __future__ import annotations

import asyncio
import logging
from typing import Any, Dict, Optional, Type, TypeVar
from urllib.parse import urljoin

import aiohttp
import backoff
from pydantic import ValidationError

from .config import SendblueConfig, config
from .api._exceptions import (
    SendblueAPIError,
    SendblueRateLimitError,
    SendblueValidationError,
    SendblueAuthError,
)

T = TypeVar("T")

logger = logging.getLogger(__name__)


class SendblueClient:
    """Async client for interacting with the Sendblue API.

    Handles authentication headers, optional response parsing with Pydantic,
    retries, and basic client-side pacing.
    """

    def __init__(self, config: Optional[SendblueConfig] = None):
        """Initialize the Sendblue client.

        Args:
            config: Configuration instance. If not provided, loads from environment.
        """
        self.config = config or SendblueConfig()
        self._session: Optional[aiohttp.ClientSession] = None
        self._last_request_time: float = 0.0

    async def __aenter__(self) -> "SendblueClient":
        await self.start()
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.close()

    async def start(self) -> None:
        """Initialize the client session."""
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession(
                headers={
                    "User-Agent": "Sendblue-Python-Client/0.1.0",
                    "Accept": "application/json",
                    "Content-Type": "application/json",
                    "sb-api-key-id": self.config.api_key_id,
                    "sb-api-secret-key": self.config.api_secret_key,
                },
                timeout=aiohttp.ClientTimeout(total=self.config.timeout),
                raise_for_status=False,
            )

    async def close(self) -> None:
        if self._session and not self._session.closed:
            await self._session.close()

    async def _pacing(self) -> None:
        """Basic client-side pacing based on requests_per_second."""
        min_interval = 1.0 / max(self.config.requests_per_second, 0.1)
        now = asyncio.get_event_loop().time()
        elapsed = now - self._last_request_time
        if elapsed < min_interval:
            await asyncio.sleep(min_interval - elapsed)
        self._last_request_time = asyncio.get_event_loop().time()

    @backoff.on_exception(
        backoff.expo,
        (
            aiohttp.ClientError,
            asyncio.TimeoutError,
            SendblueRateLimitError,
        ),
        max_tries=3,
        jitter=backoff.full_jitter,
    )
    async def request(
        self,
        method: str,
        endpoint: str,
        *,
        json: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        response_model: Optional[Type[T]] = None,
    ) -> T | Dict[str, Any]:
        """Make an authenticated request to the Sendblue API.

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path (relative to base_url)
            json: JSON body
            params: Query params
            response_model: Optional Pydantic model to parse response into

        Returns:
            Parsed model instance if response_model provided, else raw dict

        Raises:
            SendblueAPIError/AuthError/RateLimitError/ValidationError
        """
        if self._session is None or self._session.closed:
            await self.start()

        url = urljoin(self.config.base_url.rstrip("/") + "/", endpoint.lstrip("/"))

        await self._pacing()

        try:
            logger.debug(
                "Making %s request to %s with params=%s json=%s", method, url, params, json
            )

            async with self._session.request(
                method=method,
                url=url,
                json=json,
                params=params,
            ) as response:
                # Some Sendblue endpoints may return empty body; guard JSON parse
                text = await response.text()
                try:
                    response_data = {} if not text else await response.json()
                except Exception:
                    response_data = {"raw": text}

                logger.debug("Received response from %s %s: %s", method, url, response_data)

                if response.status >= 400:
                    if response.status == 401:
                        raise SendblueAuthError("Invalid API credentials")
                    if response.status == 429:
                        retry_after = int(response.headers.get("Retry-After", 60))
                        raise SendblueRateLimitError(retry_after=retry_after)
                    raise SendblueAPIError(
                        f"API request failed with status {response.status}: {response_data}",
                        status_code=response.status,
                        response=response_data,
                    )

                if response_model is not None:
                    try:
                        return response_model.model_validate(response_data)  # pydantic v2
                    except ValidationError as e:
                        raise SendblueValidationError(
                            f"Failed to validate response: {e}"
                        ) from e
                return response_data

        except aiohttp.ClientError as e:
            logger.error("Request failed: %s", str(e))
            raise SendblueAPIError(f"Request failed: {str(e)}") from e
        except asyncio.TimeoutError as e:
            logger.error("Request timed out")
            raise SendblueAPIError("Request timed out") from e


# Singleton instance for easy import
client = SendblueClient()

__all__ = ["SendblueClient", "client"]