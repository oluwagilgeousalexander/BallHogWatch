'''build.py will be used in order to create  merg of all necessary dataframes thus far.
basically everything inside of bb scraper, scpaer, and wrapper will be put into a single 
df with all neccessary stats'''


import pandas as pd 
from scraper import getTouchStats, getUSGStats
from bbref_scraper import cleanSalary, debugMerge
from wrapper import nameFormatter
from settings import MIN_GAMES_PCT


def getMinGames()->int:
    '''changes minimum games throughout the season through the max amount of games played by
    on player. don't like this bc it implies that someone will play 82 games, but will use currently.'''
    gp_df = getUSGStats()
    max_games = gp_df['GP'].quantile(0.90)
    min_games = (round(max_games * MIN_GAMES_PCT))
    return min_games


def filterByMin()->pd.DataFrame:
    '''filter out players who have not played our desired minimum amount of the games
    on the season as statistical anomalies'''
    min_games = getMinGames()
    usg_df = getUSGStats()
    filtered_usg_df = usg_df[usg_df['GP']>=min_games]
    return filtered_usg_df


def mergeMasterDataFrame()->pd.DataFrame:
    '''merger and final dataframe. will be adding ppg, apg, rbg, true shooting, and LEBRON later'''
    filtered_usg_df = filterByMin()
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


