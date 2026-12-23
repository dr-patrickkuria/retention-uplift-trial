# Targeting retention offers by predicted benefit

![Targeting retention offers by predicted benefit](cover.png)

Does a retention offer work, and which customers does it work for?

## Why it matters

Customers most likely to leave are not always the ones an offer can keep. Some would stay anyway, some leave regardless, and a few are put off by the contact. A randomised trial can tell these groups apart.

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

1. Work out how many customers each arm needs to detect a given drop in churn.
2. Randomise 60,000 simulated customers separately inside five risk bands.
3. Measure the average effect with a 95% interval, counting everyone as assigned.
4. Fit one churn model per arm, and rank unseen customers by the predicted difference.

## Where it could be used

- Planning a retention or marketing trial
- Comparing targeting by benefit with targeting by risk
- Learning uplift modelling on data with a known answer

## What is in the repository

| File | Purpose |
|---|---|
| `src/uplift/core.py` | The method and the experiment |
| `tests/` | Small cases worked out by hand, and cases that should fail |
| `run.py` | Repeats the experiment with a fixed seed |
| `results.json` | The figures reported above |
| `CITATION.cff` | How to cite this work |

## Limits

The simulation makes benefit depend on price sensitivity, which the model can see. Real customers are harder to read.

All data is simulated. This repository contains no employer or customer data.

## Author

Dr. Patrick Kuria, data scientist and researcher. [Portfolio](https://dr-patrickkuria.github.io)
