'''bbref_scraper.py specifically scrapers data from the basketball reference website, which is currently
just the player salary data for the 2026-27 season. Because basketball reference was gracious enough to 
provide a customizable csv file for player salary data, I likely will not have to scrape any webpage data 
from the site itself, though that could happen in the future #weshallsee.'''


import pandas as pd
from wrapper import nameFormatter


def getPlayerSalary(csv = "data/player_salary.csv")-> pd.DataFrame:
    '''function to get player salary data from basketball reference's player salary csv file
    for the 2026-27 season. Scope of this can change in the future.'''
    df = pd.read_csv(csv, skiprows=5)
    print(df[['Player', '2026-27']])
    return df[['Player', '2026-27']]


def cleanSalary() -> pd.DataFrame:
    '''cleans up any of the salary numbers and names from player_salary.csv while also changing the 
    names to 'PLAYER_NAME' and 'SALARY' in order to keep a more consistent naming
    convention for the inevitable merge. once again bbref does some of the work for me 
    by already removing commas! :)'''
    unclean = getPlayerSalary().copy()
    cleaned = unclean.rename(columns={'Player': 'PLAYER_NAME', '2026-27': 'SALARY'})
    cleaned = cleaned.replace('', pd.NA)
    cleaned = cleaned.dropna(subset=['PLAYER_NAME', 'SALARY'])
    cleaned = cleaned.assign(PLAYER_NAME=lambda x:
                              x['PLAYER_NAME'].apply(nameFormatter))
    cleaned = cleaned.assign(SALARY=lambda x:
                  x["SALARY"].str.replace('$', '', regex=False).astype(int))
    print(cleaned)
    return(cleaned)


def debugMerge(df):
    '''temporary debugger to check for failed salary merges
    shows players who didnt match between nba api and basketball reference'''
    
    no_salary = df[df['SALARY'].isna()]
    
    print(f"\n=== MERGE DEBUGGER ===")
    print(f"Total players: {len(df)}")
    print(f"Players missing salary: {len(no_salary)}")
    print(f"Successful matches: {len(df) - len(no_salary)}")
    print(f"\nPlayers with no salary match:")
    print(no_salary[['PLAYER_NAME', 'PLAYER_ID', 'USG_PCT']].to_string())
    print("======================\n")    
    return no_salary


