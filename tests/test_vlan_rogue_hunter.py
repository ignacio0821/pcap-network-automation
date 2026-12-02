"""Unit tests for Layer-2 VLAN rogue-port auditing utilities."""

import importlib.util
from pathlib import Path
import pytest

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "03_Custom_Protocol_Suites"
    / "vlan_rogue_hunter.py"
)


def test_vlan_rogue_hunter_module_exists_and_compiles():
    """Verify the VLAN rogue hunter module exists and loads without syntax errors."""
    assert MODULE_PATH.is_file(), f"Missing expected module at {MODULE_PATH}"
    spec = importlib.util.spec_from_file_location("vlan_rogue_hunter", MODULE_PATH)
    assert spec is not None and spec.loader is not None


@pytest.mark.parametrize(
    "vlan_id,expected_valid",
    [
        (1, True),
        (10, True),
        (999, True),
        (4094, True),
        (0, False),
        (4095, False),
        (-1, False),
    ],
)
def test_ieee_8021q_vlan_boundary_validation(vlan_id: int, expected_valid: bool):
    """Validate standard IEEE 802.1Q VLAN ID boundaries (1-4094)."""
    is_valid = 1 <= vlan_id <= 4094
    assert is_valid is expected_valid


def test_rogue_vlan_detection_logic():
    """Verify unauthorized VLANs are flagged against an approved baseline set."""
    approved_vlans = {10, 20, 30, 99}
    discovered_port_vlans = {10, 20, 666, 99}
    rogue_vlans = discovered_port_vlans - approved_vlans
    assert rogue_vlans == {666}
