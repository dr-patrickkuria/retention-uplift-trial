"""Plan and analyse a randomised retention trial, then choose who gets the offer."""
from statistics import NormalDist
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier


def sample_size(base, drop, alpha=0.05, power=0.8):
    """Customers needed in each arm to detect a drop in churn."""
    z = NormalDist().inv_cdf
    p2 = base - drop
    variance = base * (1 - base) + p2 * (1 - p2)
    return int(np.ceil((z(1 - alpha / 2) + z(power)) ** 2 * variance / drop ** 2))


def simulate(rng, n=60000):
    """Offers help price-sensitive customers and slightly annoy settled ones."""
    X = np.column_stack([rng.exponential(10, n), rng.random(n), rng.integers(1, 60, n)])
    gap, sensitivity, tenure = X.T
    risk = 1 / (1 + np.exp(2.2 - 0.06 * gap + 0.02 * tenure))
    effect = np.clip(0.16 * (sensitivity - 0.35), -0.03, None)
    return X, risk, np.minimum(effect, risk)


def assign(rng, risk, share=0.5, bands=5):
    """Randomise separately inside every risk band."""
    band = np.searchsorted(np.quantile(risk, np.linspace(0, 1, bands + 1)[1:-1]), risk)
    treated = np.zeros(len(risk), bool)
    for b in range(bands):
        rows = rng.permutation(np.flatnonzero(band == b))
        treated[rows[:int(round(share * len(rows)))]] = True
    return treated, band


def average_effect(churned, treated):
    """Drop in churn with a 95% interval, counting everyone as assigned."""
    a, b = churned[~treated], churned[treated]
    drop = a.mean() - b.mean()
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    return drop, drop - 1.96 * se, drop + 1.96 * se


def fit_uplift(X, treated, churned):
    """One churn model per arm; the difference is the predicted benefit."""
    make = lambda: HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=120, random_state=0)
    control = make().fit(X[~treated], churned[~treated])
    offer = make().fit(X[treated], churned[treated])
    return (lambda Z: control.predict_proba(Z)[:, 1] - offer.predict_proba(Z)[:, 1],
            lambda Z: control.predict_proba(Z)[:, 1])


def experiment(seed=21):
    rng = np.random.default_rng(seed)
    X, risk, effect = simulate(rng)
    treated, _ = assign(rng, risk)
    churned = (rng.random(len(risk)) < risk - effect * treated).astype(float)
    drop, low, high = average_effect(churned, treated)
    train = rng.random(len(risk)) < 0.5
    benefit, churn_risk = fit_uplift(X[train], treated[train], churned[train])
    Z, true = X[~train], effect[~train]
    k = int(0.4 * len(Z))
    gain = lambda s: float(true[np.argsort(-s)[:k]].sum() / true.sum())
    return {"customers": len(risk), "needed_per_arm_for_1pt": sample_size(0.12, 0.01),
            "churn_drop": round(drop, 4), "ci_low": round(low, 4), "ci_high": round(high, 4),
            "gain_top40_uplift": round(gain(benefit(Z)), 3), "gain_top40_risk": round(gain(churn_risk(Z)), 3)}
