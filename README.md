# Targeting retention offers by predicted benefit

![Targeting retention offers by predicted benefit](cover.png)

Does a retention offer work, and which customers does it work for?

## Result

In a trial of 60,000 simulated customers, the offer cut churn by 2.0 points (95% interval 1.5 to 2.5). Offering it to the 40% with the highest predicted benefit kept the full gain. Choosing the 40% most likely to leave kept 40%.

| Share of total benefit kept, 40% of customers offered | |
|---|---|
| Highest predicted benefit | 100% |
| Highest churn risk | 40% |

## Run it

```bash
pip install -e ".[test]"
pytest
python run.py
```

`run.py` repeats the experiment with a fixed seed and writes `results.json`.

## How it works

The method is in `src/uplift/core.py`, with a short note on each function. The tests in `tests/` check it against small cases worked out by hand and against cases that should fail.

## Limits

The simulation makes benefit depend on price sensitivity, which the model can see. Real customers are harder to read.

All data is simulated. This repository contains no employer or customer data.
