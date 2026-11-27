import pytest

from src.aeroplanes import Aeroplane
from src.services import (filter_aeroplanes, get_aeroplanes_by_altitude,
                          get_top_aeroplanes, print_aeroplanes,
                          sort_aeroplanes)


@pytest.fixture
def aeroplane_1():
    return Aeroplane("bit_address", "callsign", "origin_country", False, 1.0, 1.0)


@pytest.fixture
def aeroplane_2():
    return Aeroplane("bit_address", "callsign", "origin_country2", False, 2.0, 2.0)


@pytest.fixture
def aeroplanes_list(aeroplane_1, aeroplane_2):
    return [aeroplane_1, aeroplane_2]


@pytest.fixture
def countries_list():
    return ["origin_country2"]


def test_filter_aeroplanes(aeroplanes_list, countries_list, aeroplane_2):
    sorted_aeroplanes = filter_aeroplanes(aeroplanes_list, countries_list)
    assert sorted_aeroplanes == [aeroplane_2]


def test_filter_aeroplanes_error(aeroplanes_list):
    sorted_aeroplanes = filter_aeroplanes(aeroplanes_list, [])
    assert sorted_aeroplanes == aeroplanes_list


def test_get_aeroplanes_by_altitude(aeroplanes_list, aeroplane_1):
    sorted_aeroplanes = get_aeroplanes_by_altitude(aeroplanes_list, "0.0 - 1.0")
    assert sorted_aeroplanes == [aeroplane_1]


def test_get_aeroplanes_by_altitude_error(aeroplanes_list):
    sorted_aeroplanes = get_aeroplanes_by_altitude(aeroplanes_list, "")
    assert sorted_aeroplanes == aeroplanes_list


def test_sort_aeroplanes(aeroplanes_list, aeroplane_1, aeroplane_2):
    sorted_aeroplanes = sort_aeroplanes(aeroplanes_list)
    assert sorted_aeroplanes == [aeroplane_2, aeroplane_1]


def test_get_top_aeroplanes(aeroplanes_list, aeroplane_1):
    sorted_aeroplanes = get_top_aeroplanes(aeroplanes_list, 1)
    assert sorted_aeroplanes == [aeroplane_1]


def test_get_top_aeroplanes_less_then_or_equal_zero(aeroplanes_list):
    sorted_aeroplanes = get_top_aeroplanes(aeroplanes_list, 0)
    assert sorted_aeroplanes == []


def test_print_aeroplanes(aeroplanes_list, capsys):
    print_aeroplanes(aeroplanes_list)
    captured = capsys.readouterr()
    assert (
        captured.out
        == "1. Позывной - callsign. Страна регистрации - origin_country. Скорость - "
        "1.0м/с. Высота полёта - 1.0\n"
        "2. Позывной - callsign. Страна регистрации - origin_country2. Скорость - "
        "2.0м/с. Высота полёта - 2.0\n"
    )


def test_print_aeroplanes_error(capsys):
    print_aeroplanes([])
    captured = capsys.readouterr()
    assert captured.out == "Список пуст\n"
