from __future__ import annotations

import pytest

from backend.app.core.third_party_integrations.sendblue.api import lookups


@pytest.mark.asyncio
async def test_lookup_number(dummy_client_factory):
    routes = {
        ("GET", "/v2/lookups/number"): {
            "number": "+15551230000",
            "isImessageCapable": True,
            "isSmsCapable": True,
            "carrier": "Verizon",
            "country": "US",
            "status": "OK",
        }
    }
    client = dummy_client_factory(routes)

    resp = await lookups.lookup_number(client, number="+15551230000")
    assert resp.number == "+15551230000"
    assert resp.is_imessage_capable is True
    assert resp.is_sms_capable is True
    assert resp.status == "OK"
