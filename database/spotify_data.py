"""
This file will hold the spotify data.
This will be the main file i will refer to for data.
"""
#importing my JSON file 
import json
#pathlib is used to handle file paths
from pathlib import Path
#datetime import
from datetime import datetime
#calling my cursor and connector from database_tables
from database_tables import db, mycursor

#creating cursor
mycursor = db.cursor()

#user ID for spotify
user_id = 'steven_hernandez'

"""
#creating table for spotify data
mycursor.execute(
    "CREATE TABLE spotify_master (id INT AUTO_INCREMENT PRIMARY KEY, user_id VARCHAR(50), spotify_track_uri VARCHAR(50), master_metadata_track_name VARCHAR(100), master_metadata_album_album_name VARCHAR(100), master_metadata_album_artist_name VARCHAR(100), ts DATETIME, ms_played INT)"
)
"""
#Inserting into my database
sql_into_database = """
INSERT INTO spotify_master(
    user_id, spotify_track_uri, master_metadata_track_name,
    master_metadata_album_album_name, master_metadata_album_artist_name,
    ts, ms_played
) VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

json_file_paths = ['data/Streaming_History_Audio_2025_17.json',
    'data/Streaming_History_Audio_2025_16.json']

#clearing previous entry and uploading full JSON file data
mycursor.execute("TRUNCATE TABLE spotify_master")
db.commit()


#to handle multiple files, loop through each file
for file_path in json_file_paths:
    #opening the file 
    #encoding='utf-8' ensures the JSON file is decoded correctly,
    #including any non-ASCII characters
    with open(file_path, 'r', encoding='utf-8') as spotify_data:
        file_data = json.load(spotify_data)
        #added this print to see the length of the data entries 
        print(f"{file_path} has {len(file_data)} entries")
    #looping through the data in JSON file
    for entry in file_data:
        #print(entry)
        #converting timestamp
        ts = datetime.strptime(entry['ts'], "%Y-%m-%dT%H:%M:%SZ")
        #inserting the values for each entry in SQL
        val = (user_id, entry['spotify_track_uri'], entry['master_metadata_track_name'], entry['master_metadata_album_album_name'], entry['master_metadata_album_artist_name'], ts, entry['ms_played'])
        #executing to sql database
        mycursor.execute(sql_into_database, val)

#TOTAL NUMBERS OF JSON FILE ROWS = 30,745

"""
To double check the sql datbase.
I checked under 1 artist all the songs that I listnened to 
by running the folowing code on MYSQL Workbench:
#selecting the distinct 
SELECT DISTINCT master_metadata_track_name
FROM spotify_master
WHERE master_metadata_album_artist_name = 'Yung Bans';

With this I was able to check my JSON files and verify all songs from that artist
is accounted for  
"""
db.commit()