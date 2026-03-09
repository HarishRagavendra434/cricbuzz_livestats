
CREATE TABLE players (
    id INTEGER PRIMARY KEY,
    name TEXT,
    country TEXT,
    role TEXT,
    batting_style TEXT,
    bowling_style TEXT
);

CREATE TABLE teams (
    id INTEGER PRIMARY KEY,
    name TEXT,
    country TEXT
);

CREATE TABLE venues (
    id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    country TEXT,
    capacity INTEGER
);

CREATE TABLE matches (
    id INTEGER PRIMARY KEY,
    team1_id INTEGER,
    team2_id INTEGER,
    venue_id INTEGER,
    match_date DATE,
    winner_id INTEGER
);

CREATE TABLE batting_stats (
    id INTEGER PRIMARY KEY,
    player_id INTEGER,
    match_id INTEGER,
    runs INTEGER,
    balls INTEGER,
    strike_rate REAL
);

CREATE TABLE bowling_stats (
    id INTEGER PRIMARY KEY,
    player_id INTEGER,
    match_id INTEGER,
    wickets INTEGER,
    overs REAL,
    economy REAL
);
