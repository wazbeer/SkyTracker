import pytest

from src.aeroplanes import Aeroplane


@pytest.fixture
def aeroplane_1():
    return Aeroplane("bit_address", "callsign", "origin_country", False, 1.0, 1.0)


@pytest.fixture
def aeroplane_unknown():
    return Aeroplane(None, None, None, None, None, None)


@pytest.fixture
def list_list():
    return [
        [
            "bit_address",
            "callsign",
            "origin_country",
            3,
            4,
            5,
            6,
            7,
            False,
            1.0,
            10,
            11,
            12,
            1.0,
        ]
    ]


def test_init(aeroplane_1):
    assert aeroplane_1.bit_address == "bit_address"
    assert aeroplane_1.callsign == "callsign"
    assert not aeroplane_1.on_ground
    assert aeroplane_1.geo_altitude == 1.0
    assert aeroplane_1.velocity == 1.0


def test_unknown_init(aeroplane_unknown):
    assert aeroplane_unknown.bit_address == "Unknown"
    assert aeroplane_unknown.callsign == "Unknown"
    assert not aeroplane_unknown.on_ground
    assert aeroplane_unknown.geo_altitude == 0.0
    assert aeroplane_unknown.velocity == 0.0


def test_gt(aeroplane_1, aeroplane_unknown):
    assert aeroplane_1 > aeroplane_unknown


def test_lt(aeroplane_1, aeroplane_unknown):
    assert not (aeroplane_1 < aeroplane_unknown)


def test_eq(aeroplane_1):
    assert aeroplane_1 == aeroplane_1


def test_repr(aeroplane_1):
    assert repr(aeroplane_1) == "callsign, origin_country, False, 1.0, 1.0"


def test_cast(list_list):
    planes = Aeroplane.cast_to_object_list(list_list)

    assert len(planes) == 1

    assert isinstance(planes[0], Aeroplane)

    assert planes[0].callsign == "callsign"
    assert planes[0].origin_country == "origin_country"
    assert planes[0].velocity == 1.0
    assert planes[0].geo_altitude == 1.0


def test_to_dict(aeroplane_1):
    assert aeroplane_1.to_dict() == {
        "bit_address": "bit_address",
        "callsign": "callsign",
        "origin_country": "origin_country",
        "on_ground": False,
        "geo_altitude": 1.0,
        "velocity": 1.0,
    }


def test_comparisons_with_non_aeroplane(aeroplane_1):
    assert aeroplane_1.__gt__("not a plane") == NotImplemented
    assert aeroplane_1.__lt__(123) == NotImplemented
    assert aeroplane_1.__eq__(None) == NotImplemented
