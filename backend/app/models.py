from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Team(Base):
    __tablename__ = 'teams'
    team_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    group_letter = Column(String(4))

    players = relationship('Player', back_populates='team')


class Player(Base):
    __tablename__ = 'players'
    player_id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    position = Column(String(100))
    team_id = Column(Integer, ForeignKey('teams.team_id'))
    goals = Column(Integer, default=0)

    team = relationship('Team', back_populates='players')
