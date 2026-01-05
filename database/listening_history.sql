SELECT * FROM testdatabase.listening_history;
/*
-- Altering table to auto increment the album_id
ALTER TABLE listening_history
MODIFY COLUMN id INT AUTO_INCREMENT;

INSERT INTO listening_history(user_id, track_id, played_ms)
SELECT 'steven_hernandez' AS user_id, track.track_id, sm.ms_played
FROM spotify_master AS sm
INNER JOIN tracks_table AS track ON sm.master_metadata_track_name = track.track_name;
*/
-- Altering table 
ALTER TABLE listening_history
MODIFY COLUMN played_time DOUBLE;

-- Populating played_time to seconds
UPDATE listening_history
SET played_time = played_ms / 1000
-- Safe update mode is on so the next line is the condition to update all the id's in this table
WHERE id BETWEEN 1 AND 1000000000;
