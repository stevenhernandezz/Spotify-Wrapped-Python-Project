SELECT * FROM testdatabase.album_table;
/*
-- Altering table to auto increment the album_id
ALTER TABLE album_table
MODIFY COLUMN album_id INT AUTO_INCREMENT;
 

INSERT INTO album_table(artist_id, album_name)
SELECT DISTINCT artist.artist_id, sm.master_metadata_album_album_name
FROM spotify_master AS sm
INNER JOIN artist_table AS artist 
ON sm.master_metadata_album_artist_name = artist.artist_name;
 */