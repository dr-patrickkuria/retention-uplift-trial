# Figshare entry

Copy these into the Figshare form.

**Title:** Targeting retention offers by predicted benefit: Python code and simulated experiment

**Item type:** Software

**Authors:** Patrick Kuria

**Categories (choose the closest):** Applied statistics; Statistical data science

**Keywords:** causal inference, uplift modeling, ab testing, churn, scikit learn, python, simulated data

**Licence:** MIT

**Description:**

Does a retention offer work, and which customers does it work for? This item contains a tested Python implementation and a repeatable experiment that answers the question on simulated data.

In a trial of 60,000 simulated customers, the offer cut churn by 2.0 points (95% interval 1.5 to 2.5). Offering it to the 40% with the highest predicted benefit kept the full gain. Choosing the 40% most likely to leave kept 40%.

Limitation: The simulation makes benefit depend on price sensitivity, which the model can see. Real customers are harder to read.

Contents: source code in src, tests in tests, run.py to repeat the experiment with a fixed seed, results.json with the reported figures, and cover.png. Requires Python 3.10 or later; the packages needed are listed in pyproject.toml. All data is simulated, and no employer or customer data is included.

**Files:** upload cover.png and a zip of this repository.
