"""Solutions to exercises/python/pricing.py"""
from __future__ import annotations

from statistics import NormalDist

import numpy as np
import statsmodels.formula.api as smf


def contribution_margin_pct(price, unit_cost):
    return (price - unit_cost) / price * 100


def break_even_volume_change(margin_pct, price_change_pct):
    return -price_change_pct / (margin_pct + price_change_pct) * 100


def midpoint_elasticity(p1, q1, p2, q2):
    dq = (q2 - q1) / ((q1 + q2) / 2)
    dp = (p2 - p1) / ((p1 + p2) / 2)
    return dq / dp


def best_price(unit_cost, elasticity):
    if elasticity >= -1:
        raise ValueError("No single best price unless elasticity is below -1.")
    return unit_cost * elasticity / (1 + elasticity)


def pocket_price(list_price, on_invoice_pct, off_invoice):
    price = list_price
    for pct in on_invoice_pct:
        price *= 1 - pct / 100
    return price - sum(off_invoice)


def loglog_elasticity(df):
    fit = smf.ols("np.log(units) ~ np.log(price)", df).fit()
    return float(fit.params["np.log(price)"])


def controlled_elasticity(df):
    formula = "np.log(units) ~ np.log(price) + featured + on_deal + C(store_id)"
    return float(smf.ols(formula, df).fit().params["np.log(price)"])


def rooms_to_protect(mean_demand, sd_demand, low_rate, high_rate):
    return NormalDist(mean_demand, sd_demand).inv_cdf(1 - low_rate / high_rate)
