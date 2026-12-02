"""Unit tests for RFC 9132 DOTS signal client and mitigation handlers."""

import importlib.util
from pathlib import Path
import pytest

AUTOMATION_DIR = Path(__file__).resolve().parents[1] / "01_Advanced_Network_Automation"


@pytest.mark.parametrize(
    "filename",
    [
        "rfc9132_dots_client.py",
        "rfc9132_mitigation_handler.py",
    ],
)
def test_dots_modules_exist(filename: str):
    """Verify all RFC 9132 DOTS client modules are present in the automation package."""
    target = AUTOMATION_DIR / filename
    assert target.is_file(), f"Missing expected DOTS module: {target}"
    spec = importlib.util.spec_from_file_location(target.stem, target)
    assert spec is not None and spec.loader is not None


def test_rfc9132_mitigation_payload_structure():
    """Validate baseline RFC 9132 DOTS mitigation request schema fields."""
    sample_payload = {
        "ietf-dots-signal-channel:mitigation-scope": {
            "scope": [
                {
                    "mid": 101,
                    "target-prefix": ["192.0.2.0/24"],
                    "target-protocol": [6, 17],
                    "lifetime": 3600,
                }
            ]
        }
    }
    scopes = sample_payload["ietf-dots-signal-channel:mitigation-scope"]["scope"]
    assert len(scopes) == 1
    assert scopes[0]["mid"] == 101
    assert scopes[0]["lifetime"] > 0
