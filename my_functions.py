import pandas as pd

def normalize_data(population : pd.Series, data : pd.Series) -> pd.Series:
    """Works on pandas data frame Series -> all in one call"""
    """Returns the data per 100.000 population"""
    population = population.mask(population <= 0, other=None) # prevent / 0 division
    return (data / population * 100_000)

def get_east_west(state: str) -> str:
    """Maps German federal states to east / west german region -> returns string containing `west` or `east`, None on error"""
    # using official federal state abbreviations: https://www.datenportal.bmftr.bund.de/portal/de/G122.html
    east_germany = ["BE", "BB", "MV", "SN", "ST", "TH"]
    west_germany = ["BW", "BY", "HB", "HH", "HE", "NI", "NW", "RP", "SL", "SH"]
    if (state in east_germany):
        return "east"
    elif (state in west_germany):
        return "west"
    else: 
        return None
