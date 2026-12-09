"""Project 1 solve_growth_shift, copied unchanged; imports adapted to vendored model.
Source: evidence/project1/part3_analysis.py (retained original).
"""
from copy import deepcopy
from vendor import hd_model as model

def solve_growth_shift(base_inputs, target, lower=-0.05, upper=0.10):
    if any(g + lower <= -1 or g + upper <= -1 for g in base_inputs["growth"]):
        return None, "invalid bracket: annual growth would be -100% or below"

    def price(shift):
        inputs = deepcopy(base_inputs)
        inputs["growth"] = [g + shift for g in inputs["growth"]]
        forecast = model.run_forecast(inputs)
        return model.value_fcff(forecast["FCFF"], inputs["wacc"], inputs["terminal_growth"])["value_per_share"]

    lo_value, hi_value = price(lower), price(upper)
    if not min(lo_value, hi_value) <= target <= max(lo_value, hi_value):
        return None, f"no solution in bracket ({lo_value:.2f} to {hi_value:.2f})"
    lo, hi = lower, upper
    increasing = hi_value > lo_value
    for _ in range(100):
        mid = (lo + hi) / 2
        value = price(mid)
        if abs(value - target) < 0.0001:
            return mid, "solved"
        if (value < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2, "solved"
