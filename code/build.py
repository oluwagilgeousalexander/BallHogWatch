'''build.py will be used in order to create  merg of all necessary dataframes thus far.
basically everything inside of bb scraper, scpaer, and wrapper will be put into a single 
df with all neccessary stats'''


import pandas as pd 
from scraper import getTouchStats, getUSGStats
from bbref_scraper import cleanSalary, debugMerge
from wrapper import nameFormatter
from settings import MIN_GAMES_PCT


def getMinGames(df: pd.DataFrame) -> int:
    '''dynamically calculates minimum games threshold
    based on 90th percentile of games played this season'''
    max_games = df['GP'].quantile(0.90)
    return round(max_games * MIN_GAMES_PCT)

def filterByMinGames(df: pd.DataFrame) -> pd.DataFrame:
    '''filter out players who have not played our desired minimum amount of games
    on the season to remove statistical anomalies'''
    min_games = getMinGames(df)
    filtered_df = df[df['GP'] >= min_games]
    print(f"Min games threshold: {min_games}")
    print(f"Players remaining: {len(filtered_df)}")
    return filtered_df


def mergeMasterDataFrame()->pd.DataFrame:
    '''merger and final dataframe. will be adding ppg, apg, rbg, true shooting, and LEBRON later'''
    usg_df = getUSGStats()
    filtered_usg_df = filterByMinGames(usg_df)
    touch_df = getTouchStats()
    salary_df = cleanSalary()
    df = filtered_usg_df.merge(touch_df[['PLAYER_ID', 'TOUCHES', 'TIME_OF_POSS']], 
                      on="PLAYER_ID", how="left")
    df = df.assign(PLAYER_NAME=lambda x:
                   x['PLAYER_NAME'].apply(nameFormatter))
    unfiltered_df = df.merge(salary_df,
                        on="PLAYER_NAME", how="left")
    #any remaining names caught by the debugger are mins that we'll disregard
    #for the purpose of this assignment
    master_df = unfiltered_df.dropna(subset=['SALARY', 'GP'])
    print(master_df)
    return master_df


