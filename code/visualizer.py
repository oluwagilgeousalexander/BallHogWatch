''' this will be our visualizer for our ball hog plotter. It will plot two things --
a leaderboard of our biggest ballhogs in the league, and a scatterplot judging value score 
and ball hog score.'''

'''visualizer.py creates all visualizations for the ball hog watch project
using matplotlib for clean static charts suitable for portfolio presentation'''

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd
import numpy as np

def plotLeaderboard(df: pd.DataFrame) -> None:
    '''horizontal bar chart of top 20 ball hogs
    colored by value score'''
    top20 = df.nlargest(20, 'BALL_HOG_SCORE').sort_values('BALL_HOG_SCORE')   
    colors = ['#d73027' if v < 0 else '#1a9850' 
              for v in top20['VALUE_SCORE']]  
    fig, ax = plt.subplots(figsize=(12, 8))
    bars = ax.barh(top20['PLAYER_NAME'], top20['BALL_HOG_SCORE'], 
                   color=colors, edgecolor='white', linewidth=0.5)
    for bar, score in zip(bars, top20['BALL_HOG_SCORE']):
        ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                f'{score:.1f}', va='center', fontsize=9)
    positive = mpatches.Patch(color='#1a9850', label='Positive Value Score')
    negative = mpatches.Patch(color='#d73027', label='Negative Value Score')
    ax.legend(handles=[positive, negative], loc='lower right') 
    ax.set_xlabel('Ball Hog Score', fontsize=12)
    ax.set_title('Ball Hog Watch — Top 20 Ball Hogs 2026-27', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xlim(0, top20['BALL_HOG_SCORE'].max() * 1.12)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False) 
    plt.tight_layout()
    plt.savefig('data/leaderboard.png', dpi=150, bbox_inches='tight')
    plt.show()
    return fig


def plotBallHogScatter(df: pd.DataFrame) -> None:
    '''scatter plot of ball hog score vs value score with dot size representing salary
    find the biggest ball hogs and sorriest players all at once'''
    mean_val = df['VALUE_SCORE'].mean()
    std_val = df['VALUE_SCORE'].std()
    filtered = df[df['VALUE_SCORE'] >= mean_val - 2 * std_val]
    fig, ax = plt.subplots(figsize=(14, 9))
    salary_normalized = (filtered['SALARY'] / filtered['SALARY'].max()) * 1000
    colors = ['#d73027' if v < 0 else '#1a9850' for v in filtered['VALUE_SCORE']]
    ax.scatter(filtered['BALL_HOG_SCORE'], filtered['VALUE_SCORE'],
               s=salary_normalized, c=colors, alpha=0.6,
               edgecolors='white', linewidth=0.5)
    for _, player in filtered.nlargest(20, 'BALL_HOG_SCORE').iterrows():
        ax.annotate(player['PLAYER_NAME'].split()[-1],
                    (player['BALL_HOG_SCORE'], player['VALUE_SCORE']),
                    textcoords='offset points', xytext=(5, 5),
                    fontsize=7, alpha=0.9)
    for _, player in filtered.nlargest(5, 'VALUE_SCORE').iterrows():
        ax.annotate(player['PLAYER_NAME'].split()[-1],
                    (player['BALL_HOG_SCORE'], player['VALUE_SCORE']),
                    textcoords='offset points', xytext=(5, 5),
                    fontsize=7, color='#1a9850', alpha=0.9)
    median_hog = filtered['BALL_HOG_SCORE'].median()
    median_value = filtered['VALUE_SCORE'].median()
    ax.axhline(y=median_value, color='gray', linestyle='--', alpha=0.4, linewidth=1)
    ax.axvline(x=median_hog, color='gray', linestyle='--', alpha=0.4, linewidth=1)
    ax.text(filtered['BALL_HOG_SCORE'].max() * 0.92,
            filtered['VALUE_SCORE'].max() * 0.90,
            'Certified Ball Hog', fontsize=9,
            color='#1a9850', fontweight='bold', alpha=0.7)
    ax.text(filtered['BALL_HOG_SCORE'].max() * 0.92,
            filtered['VALUE_SCORE'].min() * 0.70,
            'Shot Chuckers', fontsize=9,
            color='#d73027', fontweight='bold', alpha=0.7)
    ax.text(filtered['BALL_HOG_SCORE'].min() * 1.05,
            filtered['VALUE_SCORE'].max() * 0.90,
            'Sharing is\nCaring', fontsize=9,
            color='#1a9850', fontweight='bold', alpha=0.7)
    ax.text(filtered['BALL_HOG_SCORE'].min() * 1.05,
            filtered['VALUE_SCORE'].min() * 0.70,
            'Just a\nBody', fontsize=9,
            color='#d73027', fontweight='bold', alpha=0.7)
    for salary, label in [(10000000, '$10M'), (30000000, '$30M'), (50000000, '$50M')]:
        ax.scatter([], [], s=(salary/filtered['SALARY'].max())*1000,
                  c='gray', alpha=0.5, label=label)
    ax.legend(title='Salary', loc='upper left', fontsize=8)
    ax.set_xlabel('Ball Hog Score', fontsize=12)
    ax.set_ylabel('Value Score (Net Rating / $10M)', fontsize=12)
    ax.set_title('Ball Hog Watch — Value vs Dominance 2026-27',
                 fontsize=14, fontweight='bold', pad=15)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig('data/scatter.png', dpi=150, bbox_inches='tight')
    return fig