from __future__ import annotations

from typing import Any, Dict

from ..client import SendblueClient


async def bulk_create_contacts(client: SendblueClient, *, data: Dict[str, Any]) -> Dict[str, Any]:
    """Create many contacts in bulk.

    POST /v2/contacts/bulk
    """
    return await client.request(
        "POST",
        "/v2/contacts/bulk",
        json=data,
    )


async def bulk_delete_contacts(client: SendblueClient, *, data: Dict[str, Any]) -> Dict[str, Any]:
    """Delete many contacts in bulk.

    DELETE /v2/contacts/bulk
    """
    return await client.request(
        "DELETE",
        "/v2/contacts/bulk",
        json=data,
    )
