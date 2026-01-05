"""
This file is setup to get queries from my SQL database.
This file will hold all information such as:
    Most played artist
    Most played song
    Top 5 artist etc..
"""
#calling my cursor and connector from database_tables
from database.database_tables import db, mycursor

#creating cursor
mycursor = db.cursor()

#SQL query to get top 5 artist and hours listened
"""
Selecting artist name
    Rounding listening time from seconds to hours listened.
From listening history as an alias LH
INNER JOIN tracks table as TB and get track id
INNER JOIN artist table as artist and get artist id
GROUP BY artist name
ORDER BY descending order
LIMIT 5
"""
most_played_artist_query = """
    SELECT artist.artist_name,
        ROUND(SUM(LH.played_time) / 3600, 2) AS hours_listened
    FROM listening_history LH
    INNER JOIN tracks_table as TB ON LH.track_id = TB.track_id
    INNER JOIN artist_table as artist ON TB.artist_id = artist.artist_id
    GROUP BY artist.artist_name
    ORDER BY hours_listened DESC
    LIMIT 5;
"""

#executing query 
mycursor.execute(most_played_artist_query)
top_artist = mycursor.fetchall()

#pring rows
print("\nHere is your top 5 artist of the year!")
for artist_name, hours in top_artist:
    print(f"Artist: {artist_name}: {hours} hours")

#SQL query to get top 5 tracks of the year and hours listened'
"""
Selecting track name
    Rounding listening time from seconds to hours listened.
From listening history as an alias LH
INNER JOIN tracks table as TB and get track id
GROUP BY track name
ORDER BY descending order
LIMIT 5
"""
most_played_song_query = """
    SELECT tracks.track_name, 
        ROUND(SUM(LH.played_time)/ 3600, 2) AS hours_listened
    FROM listening_history as LH
    INNER JOIN tracks_table as tracks ON tracks.track_id = LH.track_id
    GROUP BY tracks.track_name
    ORDER BY hours_listened DESC
    LIMIT 5;
"""

#executing query 
mycursor.execute(most_played_song_query)
top_tracks = mycursor.fetchall()

#pring rows
print("\nHere is your top 5 tracks of the year!")
for track_name, hours in top_tracks:
    print(f"Track name: {track_name}: {hours} hours")

# Close connections
mycursor.close()
db.close()