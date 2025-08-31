from __future__ import annotations

import pytest

from backend.app.core.third_party_integrations.sendblue.api import contacts


@pytest.mark.asyncio
async def test_count_contacts(dummy_client_factory):
    routes = {("GET", "/v2/contacts/count"): {"count": 42, "status": "OK"}}
    client = dummy_client_factory(routes)

    resp = await contacts.count_contacts(client)
    assert resp.count == 42


@pytest.mark.asyncio
async def test_create_contact(dummy_client_factory):
    routes = {
        ("POST", "/v2/contacts"): {
            "id": "ct_1",
            "firstName": "Ada",
            "lastName": "Lovelace",
            "number": "+1555",
            "optedOut": False,
        }
    }
    client = dummy_client_factory(routes)

    c = await contacts.create_contact(client, data={"firstName": "Ada", "number": "+1555"})
    assert c.id == "ct_1"
    assert c.first_name == "Ada"


@pytest.mark.asyncio
async def test_delete_contact(dummy_client_factory):
    routes = {("DELETE", "/v2/contacts/ct_1"): {"status": "OK"}}
    client = dummy_client_factory(routes)

    resp = await contacts.delete_contact(client, contact_id="ct_1")
    assert resp["status"] == "OK"


@pytest.mark.asyncio
async def test_list_contacts(dummy_client_factory):
    routes = {
        ("GET", "/v2/contacts"): {
            "data": [
                {"id": "ct_1", "firstName": "Ada"},
                {"id": "ct_2", "firstName": "Alan"},
            ],
            "pagination": {"hasMore": False, "limit": 2, "offset": 0, "total": 2},
            "status": "OK",
        }
    }
    client = dummy_client_factory(routes)

    resp = await contacts.list_contacts(client, params={"limit": 2})
    assert len(resp.data) == 2
    assert resp.pagination and resp.pagination.limit == 2


@pytest.mark.asyncio
async def test_retrieve_contact(dummy_client_factory):
    routes = {("GET", "/v2/contacts/ct_1"): {"id": "ct_1", "firstName": "Ada"}}
    client = dummy_client_factory(routes)

    c = await contacts.retrieve_contact(client, contact_id="ct_1")
    assert c.id == "ct_1"
    assert c.first_name == "Ada"


@pytest.mark.asyncio
async def test_update_contact(dummy_client_factory):
    routes = {("PATCH", "/v2/contacts/ct_1"): {"id": "ct_1", "firstName": "Ada", "lastName": "L."}}
    client = dummy_client_factory(routes)

    c = await contacts.update_contact(client, contact_id="ct_1", data={"lastName": "L."})
    assert c.last_name == "L."


@pytest.mark.asyncio
async def test_verify_contact(dummy_client_factory):
    routes = {
        ("POST", "/v2/contacts/verify"): {
            "valid": True,
            "normalizedNumber": "+15551230000",
            "status": "OK",
        }
    }
    client = dummy_client_factory(routes)

    resp = await contacts.verify_contact(client, data={"number": "+1 (555) 123-0000"})
    assert resp.valid is True
    assert resp.normalized_number == "+15551230000"
