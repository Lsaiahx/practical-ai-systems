"""Score a delivery offer by net pay, mileage, and time.

Public demo of the decision rules Isaiah uses for Walmart Spark offers.
No private financial data is included.
"""

from dataclasses import dataclass


OPERATING_COST_PER_MILE = 0.35
MIN_NET_PER_MILE = 1.75
MIN_NET_PER_HOUR = 19.00


@dataclass
class Offer:
    gross_pay: float
    miles: float
    minutes: int
    stops: int = 1
    deadhead_miles: float = 0.0


@dataclass
class Score:
    decision: str
    net_pay: float
    net_per_mile: float
    net_per_hour: float
    total_miles: float
    reasons: list[str]


def score_offer(offer: Offer) -> Score:
    total_miles = offer.miles + offer.deadhead_miles
    net_pay = offer.gross_pay - (total_miles * OPERATING_COST_PER_MILE)
    hours = offer.minutes / 60
    net_per_mile = net_pay / total_miles if total_miles else 0
    net_per_hour = net_pay / hours if hours else 0

    reasons = []
    if net_per_mile >= MIN_NET_PER_MILE:
        reasons.append(f"net ${net_per_mile:.2f}/mile meets the $1.75 rule")
    if net_per_hour >= MIN_NET_PER_HOUR:
        reasons.append(f"net ${net_per_hour:.2f}/hour meets the $19 rule")
    if offer.deadhead_miles:
        reasons.append(f"includes {offer.deadhead_miles:.1f} return deadhead miles")
    if offer.stops > 15:
        reasons.append(f"{offer.stops} stops needs a clear pay premium")

    decision = "ACCEPT" if reasons and (
        net_per_mile >= MIN_NET_PER_MILE or net_per_hour >= MIN_NET_PER_HOUR
    ) else "REJECT"
    if decision == "REJECT":
        reasons.append("does not meet the mileage or hourly net-pay rule")

    return Score(
        decision=decision,
        net_pay=round(net_pay, 2),
        net_per_mile=round(net_per_mile, 2),
        net_per_hour=round(net_per_hour, 2),
        total_miles=round(total_miles, 1),
        reasons=reasons,
    )


if __name__ == "__main__":
    examples = [
        Offer(gross_pay=51.24, miles=6.4, minutes=55, stops=2),
        Offer(gross_pay=76.00, miles=89.3, minutes=165, stops=1),
        Offer(gross_pay=78.80, miles=39.2, minutes=131, stops=25),
    ]
    for offer in examples:
        result = score_offer(offer)
        print(
            f"{result.decision}: net ${result.net_pay:.2f}, "
            f"${result.net_per_mile:.2f}/mile, ${result.net_per_hour:.2f}/hour"
        )
        for reason in result.reasons:
            print(f"  - {reason}")
