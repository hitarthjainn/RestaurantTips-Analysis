# Restaurant Tips Analysis

This is a small data analysis project in Python. I looked at 244 restaurant bills to see what affects how much people tip.

## Questions

1. How much do people usually tip?
2. Does the day, lunch or dinner, smoking, or gender change the tip?
3. Do bigger groups or bigger bills tip differently?

## Data

The dataset has 244 bills with these columns: total_bill, tip, gender, smoker, day, time (lunch or dinner) and size (group size). I got it from the seaborn-data repository on GitHub:
https://github.com/mwaskom/seaborn-data

I renamed the original `sex` column to `gender`.

## What the script does

- Loads the data with pandas
- Checks for missing and duplicate values
- Makes a new column for tip as a percentage of the bill
- Compares the average tip percentage across groups
- Saves two charts in the `images` folder

## What I found

- People tip about 16% of the bill on average.
- Day, lunch or dinner, smoker or not, and gender make very little difference. All the averages are between 15% and 17%.
- Bigger bills tip a slightly lower percentage (correlation of -0.34).
- Tables of 2 tip a bit more than tables of 3 or 4.
- The dataset is small, so these are only rough patterns.

![Tip by group](images/tip_by_group.png)

![Bill vs tip percent](images/bill_vs_tip_percent.png)

## Files

- `tips_analysis.py`: the analysis script
- `data/tips.csv`: the data
- `images/`: the charts
- `results.txt`: the numbers the script prints

## How to run

```
pip install -r requirements.txt
python tips_analysis.py
```

## Tools

Python, pandas, matplotlib, seaborn
