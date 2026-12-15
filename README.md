# 🏀 Ball Hog Watch

A data analytics tool that measures ball dominance and value in the NBA, 
built with Python, Pandas, Matplotlib, and Streamlit.

---

## What is Ball Hog Watch?

Ball Hog Watch pulls NBA data, calculates how much each player dominates 
the ball, and checks whether they're actually worth it. That's it.

Using an  stupid amount of hard to read and sift through player data, this application looks to find who's the best and biggest ball hog in the NBA, who's just chucking shots, and who shouldn't be here at all.
---

## How It Works

Ball Hog Watch pulls data from two sources:
- **NBA API** — usage rate, assist percentage, time of possession, net rating
- **Basketball Reference** — player salary data for the 2026-27 season

Three metrics combine into a single **Ball Hog Score (0–100)**:

| Metric | Weight | Why |
|--------|--------|-----|
| Usage Rate (normalized) | 50% | Primary measure of possession demand |
| Possession Rate (normalized) | 35% | How much of their court time they hold the ball |
| Assist % penalty | 15% | Slight penalty for unwillingness to create for others |

Players are then plotted against a **Value Score** — their Net Rating divided 
by salary in tens of millions — to answer the real question: *are they earning 
their dominance?*

---

## A Note on the Methodology

I am not a statistician. The weights in this formula are intentional but 
ultimately somewhat arbitrary — they reflect my own basketball intuition 
rather than a rigorous statistical model. The decision to weight usage most 
heavily and treat assist rate as a minor penalty was deliberate: I didn't want 
high-volume creators like Luka Doncic automatically disqualified just because 
they also pass. Ball dominance and ball hogging are not the same thing, and 
the formula tries to reflect that.

This project will be updated as my experience in data science grows. Future 
versions may include:
- A more sophisticated value metric (LEBRON, EPM) when data access allows
- Historical season comparisons
- Play type data for more precise possession measurement
- A proper statistical justification for the weights

---

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

You will need a `data/player_salary.csv` file downloaded from 
[Basketball Reference](https://www.basketball-reference.com/contracts/players.html).

---

## Stack

- Python
- NBA API
- Pandas
- Matplotlib
- Streamlit
- Basketball Reference

---

*Built by Emmanuel — data science student, basketball fan, work in progress.*