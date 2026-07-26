from pydantic import BaseModel
from typing import Optional


class TeamBase(BaseModel):
    team_id: int
    name: str
    group_letter: Optional[str]


class TeamOut(TeamBase):
    class Config:
        orm_mode = True


class PlayerBase(BaseModel):
    player_id: int
    name: str
    position: Optional[str]
    team_id: int
    goals: int = 0


class PlayerOut(PlayerBase):
    class Config:
        orm_mode = True
