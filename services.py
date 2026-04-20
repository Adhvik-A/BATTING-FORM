from typing import List
from schemas import InningsInput


def calc_sr(runs, balls):
    return (runs / balls) * 100 if balls else 0


def calculate_form_rating(sr, boundary_pct, avg_runs):
    score = 0

    # Strike rate
    if sr > 140:
        score += 3
    elif sr >= 110:
        score += 2
    else:
        score += 1

    # Boundary %
    if boundary_pct > 50:
        score += 3
    elif boundary_pct >= 30:
        score += 2
    else:
        score += 1

    # Average runs
    if avg_runs > 50:
        score += 4
    elif avg_runs >= 30:
        score += 3
    else:
        score += 2

    return min(score, 10)


def form_label(score):
    if score >= 9:
        return "🔥 Explosive Form"
    elif score >= 7:
        return "🟢 Good Form"
    elif score >= 5:
        return "🟡 Average Form"
    else:
        return "🔴 Poor Form"


def predict_score(avg_runs, sr, boundary_pct, home_sr, away_sr):
    base = avg_runs

    # strike rate impact
    if sr > 140:
        base *= 1.25
    elif sr < 110:
        base *= 0.9
    else:
        base *= 1.1

    # boundary impact
    if boundary_pct > 50:
        base *= 1.15
    else:
        base *= 0.9

    # venue consistency
    base *= 1.05 if home_sr > away_sr else 0.95

    expected = round(base, 2)

    return {
        "expected_runs": expected,
        "range_low": round(expected * 0.7, 2),
        "range_high": round(expected * 1.3, 2),
        "confidence": "High" if expected > 40 else "Medium" if expected > 20 else "Low"
    }


def calculate_player_form(player: str, innings: List[InningsInput]):
    total_runs = total_balls = 0
    total_fours = total_sixes = 0

    fifties = hundreds = 0

    home_runs = home_balls = 0
    away_runs = away_balls = 0

    for i in innings:
        total_runs += i.runs
        total_balls += i.balls
        total_fours += i.fours
        total_sixes += i.sixes

        # milestones
        if i.runs >= 100:
            hundreds += 1
        elif i.runs >= 50:
            fifties += 1

        # venue split
        if i.venue_type == "home":
            home_runs += i.runs
            home_balls += i.balls
        else:
            away_runs += i.runs
            away_balls += i.balls

    innings_count = len(innings)

    sr = calc_sr(total_runs, total_balls)

    boundary_runs = (total_fours * 4) + (total_sixes * 6)
    boundary_pct = (boundary_runs / total_runs) * 100 if total_runs else 0

    avg_runs = total_runs / innings_count if innings_count else 0

    home_sr = calc_sr(home_runs, home_balls)
    away_sr = calc_sr(away_runs, away_balls)

    form_score = calculate_form_rating(sr, boundary_pct, avg_runs)
    label = form_label(form_score)

    prediction = predict_score(avg_runs, sr, boundary_pct, home_sr, away_sr)

    return {
        "player": player,
        "innings_count": innings_count,
        "runs": total_runs,
        "balls": total_balls,
        "strike_rate": round(sr, 2),
        "fours": total_fours,
        "sixes": total_sixes,
        "boundary_runs": boundary_runs,
        "boundary_percentage": round(boundary_pct, 2),
        "fifties": fifties,
        "hundreds": hundreds,

        "home": {
            "runs": home_runs,
            "balls": home_balls,
            "strike_rate": round(home_sr, 2)
        },
        "away": {
            "runs": away_runs,
            "balls": away_balls,
            "strike_rate": round(away_sr, 2)
        },

        "predictive_score": prediction,

        "form_rating": form_score,
        "form_label": label
    }