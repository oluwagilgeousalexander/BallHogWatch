''' wrapper.py - collection of wrapper functions. As stated in the header, this file will 
be a collection of wrapper functions that I will make purely because the nba api is incredibly 
ugly to call and I want to make it easier to use. Due to fact that I'm pantsing the scope of this
project, I will likely be adding to this file as I go along, but this effectively the 'skeleton'
of the rest of this project.'''


from nba_api.stats.static import players
from nba_api.stats.endpoints import LeagueDashPlayerBioStats, LeagueDashPtStats
import time
import pandas as pd
import unicodedata


def getPlayerID(full_name: str):
    '''getPlayerID is a wrapper function made in order to get a players id
    without having to write the full function. using getPlayerID i want to be able to grab 
    a player's id by their full name, in order to make later functions easier to call. 
    i want to change this to accept more optional paramenters and perhaps even just be a full
    one search function later. If the player is not found, it will return None and print "Player not found"'''
    player = (players.find_players_by_full_name(full_name))
    time.sleep(1)
    if not player:
        print("Player not found")
        return None
    if len(player) > 1:
        print("Multiple players found, please specify full name")
        return None
    player_ID = player[0]['id']
    return player_ID


def nameFormatter(name:str)->str:
    '''formats names that pop up different inside of bbref and basketball index.
    removes . in the middle ofnames and special characters. '''
    if pd.isna(name):
        return name
    name = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode('ascii')
    suffixes = [' Jr.', ' Sr.', ' Jr', ' II', ' III', ' IV']
    for suffix in suffixes:
        name = name.replace(suffix, '')
    name = name.replace('.', '')
    return name.strip()


print(players.find_players_by_full_name("Shai Gilgeous-Alexander"))
