from __future__ import annotations

from typing import Any, Dict

from ..client import SendblueClient
from ._models import LookupNumberResponse


async def lookup_number(client: SendblueClient, *, number: str, params: Dict[str, Any] | None = None) -> LookupNumberResponse:
    params = {"number": number, **(params or {})}
    return await client.request(
        "GET",
        "/v2/lookups/number",
        params=params,
        response_model=LookupNumberResponse,
    )
