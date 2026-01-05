"""
Creating/editing database tables
"""

#create the connection to SQL
import mysql.connector

#accessing the local SQL database
db = mysql.connector.connect(host = "localhost",
                              user = "root",
                              passwd = "root",
                              database = "testdatabase")

#creating cursor
mycursor = db.cursor()

#creating table in SQL database
"""
The tables below will be used to then JOIN the master spotify data where the apporpriate data will be stored

TABLE LAYOUTS
artist table:
    artist_id
    artist_name
    artist_genre

Tracks table:
    track_id
    track_name
    album_id
    artist_id
    duration_ms

Album table:
    album_id
    album_name
    artist_id

Listining History:
    User_id
    track_id
    played_ms
    played_time (this will handle date)

based on this layout, I will be able to handle large amounts of data with no overlapping (ex: Taylor Swift, taylor Swift...). 
Similarly with tracks and users (this will handle multipl users)


#creating the artist table 
mycursor.execute(
    "CREATE TABLE artist_table (artist_id VARCHAR(50) PRIMARY KEY, artist_name VARCHAR(100), artist_genre VARCHAR(50))"
)

#creating tracks table
mycursor.execute(
    "CREATE TABLE tracks_table (track_id VARCHAR(50) PRIMARY KEY, artist_id VARCHAR(50), album_id VARCHAR(50), track_name VARCHAR(100), duration_ms INT)"
)

#creating album table
mycursor.execute(
    "CREATE TABLE album_table (album_id VARCHAR(50) PRIMARY KEY, artist_id VARCHAR(50), album_name VARCHAR(100))"
)

#creating listening history table
mycursor.execute(
    "CREATE TABLE listening_history (id INT AUTO_INCREMENT PRIMARY KEY, user_id VARCHAR(50), track_id VARCHAR(50), played_time DATETIME, played_ms INT)"
)
"""

