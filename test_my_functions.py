from my_functions import get_east_west, normalize_data

# define tests

def test_get_east_west():
    assert get_east_west("BE") == "east"
    assert get_east_west("BY") == "west"
    assert get_east_west("HE") == "west"

def test_get_east_west_nullable():
    assert get_east_west("AHHHHH") == None
    assert get_east_west("ZZ") == None

def test_normalize_data():
    assert normalize_data(200000, 2) == 1
    assert normalize_data(50000, 4) == 8

def test_normalize_data_nullable():
    assert normalize_data(0, 0) == None
    assert normalize_data(10, 0) == 0
    assert normalize_data(0, 10) == None
