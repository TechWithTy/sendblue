from __future__ import annotations

import pytest

from backend.app.core.third_party_integrations.sendblue.api import groups


@pytest.mark.asyncio
async def test_modify_group(dummy_client_factory):
    routes = {
        ("PATCH", "/v2/groups/gr_1"): {
            "id": "gr_1",
            "name": "VIP",
            "description": "Updated",
            "memberCount": 10,
        }
    }
    client = dummy_client_factory(routes)

    resp = await groups.modify_group(client, group_id="gr_1", data={"description": "Updated"})
    assert resp.id == "gr_1"
    assert resp.description == "Updated"


@pytest.mark.asyncio
async def test_send_group_message(dummy_client_factory):
    routes = {
        ("POST", "/v2/groups/gr_1/messages"): {
            "message_handle": "msg_gr_1",
            "status": "QUEUED",
            "group_id": "gr_1",
        }
    }
    client = dummy_client_factory(routes)

    msg = await groups.send_group_message(client, group_id="gr_1", data={"content": "Hello group"})
    assert msg.message_handle == "msg_gr_1"
    assert msg.status == "QUEUED"
