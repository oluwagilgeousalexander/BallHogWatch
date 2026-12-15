from build import mergeMasterDataFrame
from analysis import addPossesionRate, addValueScore, ballHogScore, getAllBallHogs
from visualizer import plotLeaderboard, plotBallHogScatter

def main():
    df = mergeMasterDataFrame()
    df = addPossesionRate(df)
    df = addValueScore(df)
    df = ballHogScore(df)
    ball_hogs = getAllBallHogs(df)
    
    print("\n=== BALL HOG WATCH 2026-27 ===")
    print(ball_hogs[['PLAYER_NAME', 'USG_PCT', 'BALL_HOG_SCORE', 
                      'VALUE_SCORE', 'SALARY']]
          .head(20)
          .to_string(index=False))
    
    plotLeaderboard(ball_hogs)
    plotBallHogScatter(ball_hogs)

if __name__ == "__main__":
    main()