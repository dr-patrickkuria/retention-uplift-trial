import numpy as np
from uplift.core import assign, average_effect, sample_size


def test_every_band_is_balanced():
    rng = np.random.default_rng(0)
    treated, band = assign(rng, rng.random(1000))
    assert all(abs(treated[band == b].mean() - 0.5) < 0.01 for b in range(5))


def test_smaller_effects_need_more_customers():
    assert sample_size(0.1, 0.01) > 3.5 * sample_size(0.1, 0.02)


def test_average_effect_by_hand():
    churned = np.array([1, 1, 0, 0, 1, 0, 0, 0], float)
    treated = np.array([0, 0, 0, 0, 1, 1, 1, 1], bool)
    drop, low, high = average_effect(churned, treated)
    assert drop == 0.25 and low < drop < high
