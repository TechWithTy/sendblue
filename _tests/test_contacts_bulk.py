from __future__ import annotations

import pytest

from backend.app.core.third_party_integrations.sendblue.api import contacts_bulk


@pytest.mark.asyncio
async def test_bulk_create_contacts(dummy_client_factory):
    routes = {
        ("POST", "/v2/contacts/bulk"): {
            "status": "OK",
            "created": 2,
            "failed": 0,
        }
    }
    client = dummy_client_factory(routes)

    payload = {
        "contacts": [
            {"firstName": "Ada", "number": "+1555"},
            {"firstName": "Alan", "number": "+1666"},
        ]
    }
    resp = await contacts_bulk.bulk_create_contacts(client, data=payload)
    assert resp["status"] == "OK"
    assert resp["created"] == 2


@pytest.mark.asyncio
async def test_bulk_delete_contacts(dummy_client_factory):
    routes = {
        ("DELETE", "/v2/contacts/bulk"): {
            "status": "OK",
            "deleted": 2,
        }
    }
    client = dummy_client_factory(routes)

    payload = {"ids": ["ct_1", "ct_2"]}
    resp = await contacts_bulk.bulk_delete_contacts(client, data=payload)
    assert resp["status"] == "OK"
    assert resp["deleted"] == 2
