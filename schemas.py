from pydantic import BaseModel
from typing import List, Literal


class InningsInput(BaseModel):
    runs: int
    balls: int
    fours: int = 0
    sixes: int = 0
    venue_type: Literal["home", "away"]


class PlayerFormRequest(BaseModel):
    player: str
    innings: List[InningsInput]


class VenueStats(BaseModel):
    runs: int
    balls: int
    strike_rate: float


class Prediction(BaseModel):
    expected_runs: float
    range_low: float
    range_high: float
    confidence: str


class PlayerFormResponse(BaseModel):
    player: str
    innings_count: int
    runs: int
    balls: int
    strike_rate: float
    fours: int
    sixes: int
    boundary_runs: int
    boundary_percentage: float
    fifties: int
    hundreds: int

    home: VenueStats
    away: VenueStats

    predictive_score: Prediction

    form_rating: float
    form_label: str