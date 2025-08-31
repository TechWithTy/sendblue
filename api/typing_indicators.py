from __future__ import annotations

from typing import Any, Dict

from ..client import SendblueClient
from ._models import TypingIndicatorResponse


async def send_typing_indicator(client: SendblueClient, *, data: Dict[str, Any]) -> TypingIndicatorResponse:
    """Send a typing indicator to a recipient.

    POST /v2/typing
    """
    return await client.request(
        "POST",
        "/v2/typing",
        json=data,
        response_model=TypingIndicatorResponse,
    )
