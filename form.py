from fastapi import FastAPI
from schemas import PlayerFormRequest
from services import calculate_player_form

app = FastAPI(title="Cricket Player Form + Prediction API")


@app.post("/player-form")
def player_form(request: PlayerFormRequest):
    return calculate_player_form(request.player, request.innings)