from my_functions import get_east_west, normalize_data
import pandas as pd

# define tests

def test_get_east_west():
    assert get_east_west("BE") == "east"
    assert get_east_west("BY") == "west"
    assert get_east_west("HE") == "west"

def test_get_east_west_nullable():
    assert get_east_west("AHHHHH") == None
    assert get_east_west("ZZ") == None

def test_normalize_data():
    pop = [200_000]
    data = [2]
    pop_ser = pd.Series(pop, copy=False)
    data_ser = pd.Series(data, copy=False)

    result = normalize_data(pop_ser, data_ser)
    assert result.item() == 1

    pop_ser.iloc[0] = 50_000
    data_ser.iloc[0] = 4
    result = normalize_data(pop_ser, data_ser)
    assert result.item() == 8

def test_normalize_data_nullable():
    pop = [0]
    data = [0]
    pop_ser = pd.Series(pop)
    data_ser = pd.Series(data)

    result = normalize_data(pop_ser, data_ser) 
    assert pd.isna(result.item()) == True # entries are actually NaN

    pop_ser.iloc[0] = 10
    data_ser.iloc[0] = 0
    result = normalize_data(pop_ser, data_ser) 
    assert result.item() == 0

    pop_ser.iloc[0] = 0
    data_ser.iloc[0] = 10
    result = normalize_data(pop_ser, data_ser) 
    assert pd.isna(result.item()) == True 
