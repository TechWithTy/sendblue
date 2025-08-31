from __future__ import annotations

from typing import Any, Dict, Optional

from ..client import SendblueClient
from ._models import Message, MessagesListResponse, SingleMessageResponse


async def send_message(client: SendblueClient, *, data: Dict[str, Any]) -> Message:
    """Send a message to a single recipient.

    POST /send-message
    """
    return await client.request(
        "POST",
        "/send-message",
        json=data,
        response_model=Message,
    )


async def get_message_status(client: SendblueClient, *, handle: str) -> Message:
    """Get the status for a message by its handle.

    GET /status?handle=...
    """
    return await client.request(
        "GET",
        "/status",
        params={"handle": handle},
        response_model=Message,
    )


async def list_messages(
    client: SendblueClient,
    *,
    params: Optional[Dict[str, Any]] = None,
) -> MessagesListResponse:
    """List messages with optional filters.

    GET /v2/messages
    """
    return await client.request(
        "GET",
        "/v2/messages",
        params=params or {},
        response_model=MessagesListResponse,
    )


async def retrieve_message(client: SendblueClient, *, message_id: str) -> SingleMessageResponse:
    """Retrieve a specific message by ID.

    GET /v2/messages/{id}
    """
    return await client.request(
        "GET",
        f"/v2/messages/{message_id}",
        response_model=SingleMessageResponse,
    )
