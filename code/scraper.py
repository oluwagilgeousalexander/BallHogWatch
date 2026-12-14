'''scraper.py is a file that will contain all functions that will scrape data from the 
nba api or any other source that I choose to use for this project such as basketball reference
or stats.nba.com. I will be using the nba api for now as it is the easiest to use and has the most data available,
though this likely will change once I need to collect salary data.'''

import time 
import pandas as pd
from nba_api.stats.static import players, teams
from nba_api.stats.endpoints import LeagueDashPlayerStats, LeagueDashPlayerBioStats, LeagueDashPtStats
from wrapper import getPlayerID
from settings import SEASON



def getPlayerStats()->pd.DataFrame:
    '''but will be used to get basic stats on each player, those being games played,
       ts% (avoiding anything else rn to keep it simple). recording games played 
    will be imperative for the filter that avoids statistical anomalies later'''
    df = LeagueDashPlayerStats(season=SEASON).get_data_frames()[0]
    time.sleep(1)
    player_stats = df[['PLAYER_ID', 'PLAYER_NAME', 'GP']]
    print(player_stats)
    return player_stats


def getUSGStats()-> pd.DataFrame:
    ''' function to pull league usage stats for the current season so I don't have to do it every call.
    this project will be divided into two parts, one focusing on specific players and the other for the league 
    whole where I do a general measure of 'value' for ball hogs then compare them to league average.'''
    df = LeagueDashPlayerBioStats(season=SEASON).get_data_frames()[0]
    time.sleep(1)
    usg_stats = df[[ 'PLAYER_ID', 'PLAYER_NAME', 'USG_PCT', 'AST_PCT', 'TS_PCT']]
    print(usg_stats)
    return usg_stats


def getTouchStats()-> pd.DataFrame:
    '''wrapper function to get stats for 'touch', which will be necessary later as I create
    a weighted score for ball hogs.'''
    df = LeagueDashPtStats(season=SEASON, 
                                    player_or_team='Player',
                                    pt_measure_type='Possessions').get_data_frames()[0]
    time.sleep(1)
    touch_stats = df[['PLAYER_ID', 'PLAYER_NAME', 'TIME_OF_POSS', 'TOUCHES']]
    return touch_stats

getPlayerStats()
getUSGStats()