from __future__ import annotations

from typing import Any, Dict, Optional

from ..client import SendblueClient
from ._models import Contact, ContactsListResponse, CountResponse, VerifyContactResponse


async def count_contacts(client: SendblueClient, *, params: Optional[Dict[str, Any]] = None) -> CountResponse:
    return await client.request(
        "GET",
        "/v2/contacts/count",
        params=params or {},
        response_model=CountResponse,
    )


async def create_contact(client: SendblueClient, *, data: Dict[str, Any]) -> Contact:
    return await client.request(
        "POST",
        "/v2/contacts",
        json=data,
        response_model=Contact,
    )


async def delete_contact(client: SendblueClient, *, contact_id: str) -> Dict[str, Any]:
    # Some delete endpoints return a simple status payload
    return await client.request(
        "DELETE",
        f"/v2/contacts/{contact_id}",
    )


async def list_contacts(client: SendblueClient, *, params: Optional[Dict[str, Any]] = None) -> ContactsListResponse:
    return await client.request(
        "GET",
        "/v2/contacts",
        params=params or {},
        response_model=ContactsListResponse,
    )


async def retrieve_contact(client: SendblueClient, *, contact_id: str) -> Contact:
    return await client.request(
        "GET",
        f"/v2/contacts/{contact_id}",
        response_model=Contact,
    )


async def update_contact(client: SendblueClient, *, contact_id: str, data: Dict[str, Any]) -> Contact:
    return await client.request(
        "PATCH",
        f"/v2/contacts/{contact_id}",
        json=data,
        response_model=Contact,
    )


async def verify_contact(client: SendblueClient, *, data: Dict[str, Any]) -> VerifyContactResponse:
    return await client.request(
        "POST",
        "/v2/contacts/verify",
        json=data,
        response_model=VerifyContactResponse,
    )
