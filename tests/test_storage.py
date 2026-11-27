import pytest

from src.aeroplanes import Aeroplane
from src.storage import JSONSaver


@pytest.fixture
def aeroplane_1():
    return Aeroplane("bit_address", "callsign", "origin_country", False, 1.0, 1.0)


@pytest.fixture
def aeroplane_2():
    return Aeroplane("bit_address_2", "callsign", "origin_country2", False, 2.0, 2.0)


@pytest.fixture
def temp_storage(tmp_path):
    file_path = str(tmp_path / "test_data.json")
    return JSONSaver(file_path=file_path)


def test_no_file(temp_storage: JSONSaver):
    assert temp_storage.get_aeroplane({}) == []


def test_add_aeroplane(temp_storage: JSONSaver, aeroplane_1):
    plane = aeroplane_1
    temp_storage.add_aeroplane(plane)
    data = temp_storage.get_aeroplane({})
    assert data[0].get("bit_address") == "bit_address"


def test_no_dupes(temp_storage: JSONSaver, aeroplane_1):
    plane = aeroplane_1
    temp_storage.add_aeroplane(plane)
    temp_storage.add_aeroplane(plane)
    data = temp_storage.get_aeroplane({})
    assert len(data) == 1


def test_get_aeroplane(temp_storage: JSONSaver, aeroplane_1, aeroplane_2):
    plane_1 = aeroplane_1
    plane_2 = aeroplane_2
    temp_storage.add_aeroplane(plane_1)
    temp_storage.add_aeroplane(plane_2)
    data = temp_storage.get_aeroplane({"origin_country": "origin"})
    assert len(data) == 0
    found_data = temp_storage.get_aeroplane({"origin_country": "origin_country"})
    assert len(found_data) == 1
    assert found_data[0]["callsign"] == "callsign"


def test_delete_aeroplane(temp_storage: JSONSaver, aeroplane_1):
    plane = aeroplane_1
    temp_storage.add_aeroplane(plane)
    temp_storage.delete_aeroplane(plane)
    data = temp_storage.get_aeroplane({})
    assert len(data) == 0
