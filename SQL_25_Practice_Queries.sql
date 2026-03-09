
-- Beginner Queries
SELECT name, role FROM players WHERE country='India';
SELECT * FROM matches ORDER BY match_date DESC LIMIT 10;
SELECT name, SUM(runs) as total_runs FROM batting_stats JOIN players USING(player_id) GROUP BY name ORDER BY total_runs DESC LIMIT 10;
SELECT name, city, capacity FROM venues WHERE capacity>25000 ORDER BY capacity DESC LIMIT 10;
SELECT winner_id, COUNT(*) FROM matches GROUP BY winner_id ORDER BY COUNT(*) DESC;
SELECT role, COUNT(*) FROM players GROUP BY role;
SELECT match_id, MAX(runs) FROM batting_stats GROUP BY match_id;
SELECT * FROM matches WHERE strftime('%Y', match_date)='2024';

-- Intermediate Queries
SELECT name FROM players p JOIN batting_stats b ON p.id=b.player_id GROUP BY name HAVING SUM(runs)>1000;
SELECT * FROM matches ORDER BY match_date DESC LIMIT 20;
SELECT p.name, SUM(runs) FROM batting_stats b JOIN players p ON p.id=b.player_id GROUP BY p.name;
SELECT t.name, COUNT(*) FROM teams t JOIN matches m ON t.id=m.winner_id GROUP BY t.name;
SELECT p1.name, p2.name FROM players p1 JOIN players p2 ON p1.id<>p2.id LIMIT 5;
SELECT venue_id, AVG(economy) FROM bowling_stats GROUP BY venue_id;
SELECT player_id, AVG(runs) FROM batting_stats GROUP BY player_id;
SELECT player_id, strftime('%Y', match_date), AVG(runs) FROM batting_stats JOIN matches USING(match_id) GROUP BY player_id;

-- Advanced Queries
SELECT winner_id, COUNT(*)*100.0/(SELECT COUNT(*) FROM matches) FROM matches GROUP BY winner_id;
SELECT player_id, AVG(economy) FROM bowling_stats GROUP BY player_id HAVING COUNT(*)>=10;
SELECT player_id, AVG(runs), STDDEV(runs) FROM batting_stats GROUP BY player_id;
SELECT player_id, COUNT(match_id) FROM batting_stats GROUP BY player_id HAVING COUNT(match_id)>=20;
WITH ranking AS (
SELECT player_id, SUM(runs)*0.01 AS points FROM batting_stats GROUP BY player_id)
SELECT * FROM ranking ORDER BY points DESC;
