from unittest.mock import Mock, patch

import pytest

from src.api import AeroplanesAPI


@patch("requests.get")
def test_get_coords(mock_coords):
    mock_coords.return_value.json.return_value = [
        {"boundingbox": ["10.0", "20.0", "30.0", "40.0"]}
    ]

    api = AeroplanesAPI()
    assert api.get_country_coordinates("FakeCountry") == (10.0, 20.0, 30.0, 40.0)


@patch("requests.get")
def test_get_coords_error(mock_coords):
    mock_coords.return_value.json.return_value = []

    api = AeroplanesAPI()

    with pytest.raises(ValueError):
        api.get_country_coordinates("FakeCountry")


@patch("src.api.AeroplanesAPI.get_country_coordinates")
@patch("requests.get")
def test_get_aeroplanes_success(mock_get, mock_coords):
    mock_coords.return_value = (10.0, 20.0, 30.0, 40.0)

    fake_response = Mock()
    fake_response.json.return_value = {
        "states": [
            ["addr1", "CALL1", "Spain", 0, 0, 0, 0, 0, False, 250.0, 0, 0, 0, 10000.0]
        ]
    }
    fake_response.raise_for_status.return_value = None
    mock_get.return_value = fake_response

    api = AeroplanesAPI()
    planes = api.get_aeroplanes("Spain")

    assert len(planes) == 1
    assert planes[0][1] == "CALL1"


@patch("src.api.AeroplanesAPI.get_country_coordinates")
@patch("requests.get")
def test_get_aeroplanes_failure(mock_get, mock_coords):
    mock_coords.return_value = (10.0, 20.0, 30.0, 40.0)

    fake_response = Mock()
    fake_response.json.return_value = {"states": None}
    fake_response.raise_for_status.return_value = None
    mock_get.return_value = fake_response

    api = AeroplanesAPI()
    planes = api.get_aeroplanes("FakeCountry")

    assert len(planes) == 0
