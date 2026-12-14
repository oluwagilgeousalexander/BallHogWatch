'''bbref_scraper.py specifically scrapers data from the basketball reference website, which is currently
just the player salary data for the 2026-27 season. Because basketball reference was gracious enough to 
provide a customizable csv file for player salary data, I likely will not have to scrape any webpage data 
from the site itself, though that could happen in the future #weshallsee.'''


import pandas as pd

def cleanSalary(text: str) -> int

def getPlayerSalary(csv = "data/player_salary.csv")-> pd.DataFrame:
    '''function to get player salary data from basketball reference's player salary csv file
    for the 2026-27 season. Scope of this can change in the future.'''
    df = pd.read_csv(csv, skiprows=5)
    print(df[['Player', '2026-27']])
    return df[['Player', '2026-27']]

print(getPlayerSalary())

