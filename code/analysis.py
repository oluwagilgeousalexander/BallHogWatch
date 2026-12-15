'''this will be used to create the stats necessary to decide if some if 'ball hog' or 
a lowley 'well rouded player'. certainly the most theoretical and vibe based version of 
this project, as I don't have access to the information or bg in statistics necessary to do
this justice.'''

import pandas as pd
from build import mergeMasterDataFrame
from settings import MIN_USG_PCT


def addPossesionRate(df: pd.DataFrame) -> pd.DataFrame:
    '''a proposed ballhog stat, POSSESION RATE calculates a players rate of possession
    through their time of possession over minutes per game, both of which we'll design here:)'''
    df = df.copy()
    df['MPG'] = df['MIN']/df['GP']
    df['POSSESSION_RATE'] = (df['TIME_OF_POSS']/df['MPG']).round(1)
    return df 

def addValueScore(df: pd.DataFrame) -> pd.DataFrame:
    '''another proposed stat for the purposes of this project, a players Value_Score
    is decided by the players NET_RATING/SALARY. This doesn't really acount for noise 
    or flaws with the stat net rating, but better stats are hard to come by and mostly
    paywalled. further updates may be made later'''
    df = df.copy()
    df['VALUE_SCORE'] = (df['NET_RATING']/(df['SALARY']/10000000)).round(1) #essentially value per mil
    return df 

def ballHogScore(df: pd.DataFrame)-> pd.DataFrame:
    '''finally the point of the project, a ballhog score is essentially calculated through
    weight values of a players usg rate, possession rate, and a slight pentalty for assist
    rate. these weights are a bit arbitrary, but by design it values usg total possession
    while on the floor, while devaluaing players to create for others.'''
    df = df.copy()
    normalized_usg = (df['USG_PCT'] - .15) / (0.38 - 0.15) * 100
    poss_min = df['POSSESSION_RATE'].min()
    poss_max = df['POSSESSION_RATE'].max()
    normalized_poss_rate = (df['POSSESSION_RATE'] - poss_min) / (poss_max - poss_min) * 100
    ast_penalty = (1 - df['AST_PCT']) * 100
    df['BALL_HOG_SCORE'] = (
        (normalized_usg * 0.50) +
        (normalized_poss_rate * 0.35) +
        (ast_penalty * 0.15)
    ).clip(lower=0).round(1)
    return df

def getAllBallHogs(df: pd.DataFrame) -> pd.DataFrame:
    '''this will return all players that are above a min_usg_pct cuttoff
    I chose 22 as the min usage rate as that is a bit below a std above league average, 
    and I don't want to leave average players out the score.'''
    ballHogRankings=(df[df['USG_PCT'] >= MIN_USG_PCT]
            .sort_values('BALL_HOG_SCORE', ascending=False))
    return(ballHogRankings)

df = mergeMasterDataFrame()
poss_rate_df= addPossesionRate(df)
value_score_df= addValueScore(poss_rate_df)

ball_hog_df= ballHogScore(value_score_df)

getAllBallHogs(ball_hog_df)