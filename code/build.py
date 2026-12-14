'''build.py will be used in order to create  merg of all necessary dataframes thus far.
basically everything inside of bb scraper, scpaer, and wrapper will be put into a single 
df with all neccessary stats'''


import pandas as pd 
from scraper import getPlayerStats, getTouchStats, getUSGStats
from bbref_scraper import cleanSalary, debugMerge
from wrapper import nameFormatter


def mergeMasterDataFrame()->pd.DataFrame:
    '''merger and final dataframe. will be adding ppg, apg, rbg, true shooting, and LEBRON later'''
    usg_df = getUSGStats()
    touch_df = getTouchStats()
    salary_df = cleanSalary()
    df = usg_df.merge(touch_df[['PLAYER_ID', 'TOUCHES', 'TIME_OF_POSS']], 
                      on="PLAYER_ID", how="left")
    df = df.assign(PLAYER_NAME=lambda x:
                   x['PLAYER_NAME'].apply(nameFormatter))
    master_df= df.merge(salary_df,
                        on="PLAYER_NAME", how="left")
    #any remaining names caught by the debugger are mins that we'll disregard
    #for the purpose of this assignment
    master_df = master_df.dropna(subset='SALARY')
    print(master_df)
    return master_df

mergeMasterDataFrame()