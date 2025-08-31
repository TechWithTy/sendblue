from __future__ import annotations

from typing import Any, Dict

from ..client import SendblueClient
from ._models import Group, Message


async def modify_group(client: SendblueClient, *, group_id: str, data: Dict[str, Any]) -> Group:
    """Modify a group's attributes.

    PATCH /v2/groups/{id}
    """
    return await client.request(
        "PATCH",
        f"/v2/groups/{group_id}",
        json=data,
        response_model=Group,
    )


async def send_group_message(client: SendblueClient, *, group_id: str, data: Dict[str, Any]) -> Message:
    """Send a message to a group.

    POST /v2/groups/{id}/messages
    """
    return await client.request(
        "POST",
        f"/v2/groups/{group_id}/messages",
        json=data,
        response_model=Message,
    )
