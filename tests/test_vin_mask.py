"""Tests for the mask_vin log-safe VIN helper."""

import pytest

from reynolds_connector.api.vin import mask_vin


def test_mask_upper_case_vin():
    assert mask_vin("1HGCM82633A004352") == "***********004352"


def test_mask_lower_case_vin_with_whitespace():
    assert mask_vin("  1hgcm82633a004352  ") == "***********004352"


def test_mask_invalid_vin_raises_value_error():
    with pytest.raises(ValueError):
        mask_vin("1HGCM82633A00435I")
