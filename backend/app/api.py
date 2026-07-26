from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, database

router = APIRouter(prefix="/api/v1")


@router.get('/teams', response_model=List[schemas.TeamOut])
def get_teams(db: Session = Depends(database.get_db)):
    teams = db.query(models.Team).all()
    return teams


@router.get('/players/top-scorers', response_model=List[schemas.PlayerOut])
def get_top_scorers(limit: int = 10, db: Session = Depends(database.get_db)):
    players = db.query(models.Player).order_by(models.Player.goals.desc()).limit(limit).all()
    return players
