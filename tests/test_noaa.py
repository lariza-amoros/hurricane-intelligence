import pytest

from tools.noaa import load_hurricane, parse_coordinate


def test_north_coordinate():
    assert parse_coordinate("18.5N") == 18.5


def test_west_coordinate():
    assert parse_coordinate("66.2W") == -66.2


def test_south_coordinate():
    assert parse_coordinate("12.5S") == -12.5


def test_east_coordinate():
    assert parse_coordinate("25.0E") == 25.0


def test_invalid_hurricane():
    with pytest.raises(ValueError):
        load_hurricane("NONEXISTENT_HURRICANE", 2017)


def test_fiona_returns_observations():
    observations = load_hurricane("FIONA", 2022)
    assert not observations.empty


def test_fiona_observations_are_chronological():
    observations = load_hurricane("FIONA", 2022)
    assert observations["datetime"].is_monotonic_increasing
