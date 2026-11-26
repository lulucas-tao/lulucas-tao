"""A standalone illustration with invented trades. Run: python3 label_cutoff.py"""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Observation:
    signal_date: date
    outcome_available: date
    realized_return: float


trades = [
    Observation(date(2024, 1, 31), date(2024, 3, 1), 0.02),
    Observation(date(2024, 2, 29), date(2024, 4, 1), -0.01),
]


def eligible_returns(decision_date):
    """Outcomes known by the decision day's close. These trades exit at the open."""
    return [
        trade.realized_return
        for trade in trades
        if trade.signal_date < decision_date and trade.outcome_available <= decision_date
    ]


if __name__ == "__main__":
    for decision in (date(2024, 3, 28), date(2024, 4, 1)):
        print(decision, [f"{value:+.0%}" for value in eligible_returns(decision)])
