
-- Schema SQL para World Cup Analytics 2026
-- Tablas: teams, players, matches

CREATE TABLE IF NOT EXISTS teams (
	team_id INTEGER PRIMARY KEY,
	name VARCHAR(200) NOT NULL,
	group_letter VARCHAR(4)
);

CREATE TABLE IF NOT EXISTS players (
	player_id SERIAL PRIMARY KEY,
	name VARCHAR(200) NOT NULL,
	position VARCHAR(100),
	team_id INTEGER NOT NULL REFERENCES teams(team_id) ON DELETE CASCADE,
	goals INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS matches (
	match_id SERIAL PRIMARY KEY,
	local_team_id INTEGER NOT NULL REFERENCES teams(team_id) ON DELETE CASCADE,
	visitor_team_id INTEGER NOT NULL REFERENCES teams(team_id) ON DELETE CASCADE,
	goals_local INTEGER DEFAULT 0,
	goals_visitor INTEGER DEFAULT 0,
	match_date TIMESTAMP
);

-- Índices adicionales
CREATE INDEX IF NOT EXISTS idx_players_team ON players(team_id);
CREATE INDEX IF NOT EXISTS idx_matches_local ON matches(local_team_id);
