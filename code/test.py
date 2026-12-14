# just gonna use this for testing rn prob delete this later 
from nba_api.stats.static import players, teams 
from nba_api.stats.endpoints import playercareerstats, LeagueDashPlayerBioStats, SynergyPlayTypes, LeagueDashPtStats

import pandas as pd 
season = '2026-27'
my_goat = (players.find_players_by_full_name("Shai Gilgeous-Alexander"))
print(my_goat)
goat_id= my_goat[0]['id'] #should print sga id 
print(goat_id)
# try to pull a stat from here 
goat_career = playercareerstats.PlayerCareerStats(goat_id)
df = goat_career.career_totals_post_season.get_data_frame()
print(df)
# seems to be working and i can wrap my head around it pretty easy, 
# but these functions are ugly as fuck to call and might get time consuming later to 
# sort through all this info, probably gonna stop for now and come back to this later today

# convert to a csv file to make it easier to read
df.to_csv('goat_career.csv', index=False)
# open the csv file to see if it worked
opened = pd.read_csv('goat_career.csv')
print(opened)

# do the same again, specfically grabbing usg% and ast%
season_stats = LeagueDashPlayerBioStats(season=season)
df2 =season_stats.get_data_frames()
print(df2)
print(df2[0])
goat_stats = df2[0][df2[0]['PLAYER_ID'] == goat_id]
print(goat_stats)

goat_ballhog = goat_stats[['PLAYER_ID', 'PLAYER_NAME', 'USG_PCT', 'AST_PCT']]
print(goat_ballhog)

'''want to run a check on what score possession looks like'''
import time
season_score_stats = SynergyPlayTypes(season=season,
    play_type_nullable='Isolation',
    per_mode_simple='PerGame',
    player_or_team_abbreviation='P',
    season_type_all_star='Regular Season',
    type_grouping_nullable='offensive')
time.sleep(2)
df3 = season_score_stats.get_data_frames()
print(df3)

wagwan = LeagueDashPtStats(season=season,
                           player_or_team='Player',
                           pt_measure_type='Possessions')
time.sleep(2)
df4 = wagwan.get_data_frames()[0]
print(df4[['PLAYER_NAME', 'TIME_OF_POSS', 'TOUCHES']]
      .sort_values(by='TOUCHES', ascending=False))

players.find_players_by_full_name("TJ Mcconel")