"""Lead scoring 0-100. Weights are starting points to be re-fitted on pilot data."""
def score_lead(*, has_business: bool, city_covered: bool, is_decision_maker: bool,
               has_pain: bool, team_size: int, replied_within_hour: bool) -> int:
    s = 0
    s += 20 if has_business else 0
    s += 25 if city_covered else 0
    s += 20 if is_decision_maker else 0
    s += 15 if has_pain else 0
    s += min(team_size, 50) * 0.2          # up to 10
    s += 10 if replied_within_hour else 0
    return int(round(min(s, 100)))


def tier(score: int) -> str:
    return "A" if score >= 70 else "B" if score >= 45 else "C"
