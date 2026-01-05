SELECT * FROM testdatabase.tracks_table;
/*
-- Altering table to auto increment the album_id
ALTER TABLE tracks_table
MODIFY COLUMN track_id INT AUTO_INCREMENT;

ALTER TABLE tracks_table
MODIFY track_name VARCHAR(300);
*/
-- Populating tracks table columns from spotify master table
INSERT INTO tracks_table(artist_id, album_id, track_name, duration_ms)
SELECT DISTINCT artist.artist_id, album.album_id, sm.master_metadata_track_name, sm.ms_played
FROM spotify_master AS sm

-- Inner join to get matching data from both tables
INNER JOIN artist_table AS artist ON sm.master_metadata_album_artist_name = artist.artist_name
INNER JOIN album_table AS album ON sm.master_metadata_album_album_name = album.album_name AND artist.artist_id = album.artist_id;

