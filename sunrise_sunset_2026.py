import requests
import xml.etree.ElementTree as ET
from datetime import datetime
from dateutil import tz
import sqlite3
from sqlite3 import Error
from timezonefinder import TimezoneFinder
from datetime import date, timezone, timedelta
from astral.sun import sun
from astral import LocationInfo
import pytz
import pandas as pd
import sys
##FUNCTIONS
def create_connection(db_file):
    """ create a database connection to the SQLite database
        specified by db_file
    :param db_file: database file
    :return: Connection object or None
    """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
    except Error as e:
        print(e)

    return conn

##CONNECT TO SQLITE
database = r"/Users/anujdivesh/Desktop/mac_backup/python/tides/latest/tidal.db"
conn = create_connection(database)

#READ CSV
#df = pd.read_csv('locales.csv')
tf = TimezoneFinder()


result = conn.execute("SELECT * FROM country_mapper")

# Loop through the results
for row in result.fetchall():
    
    station_id = row[3]
    lat = row[6]
    lon = row[7]
    print(f'ID: {station_id}, Lat: {lat}, Lon: {lon}')
    timezone_name = tf.timezone_at(lng=lon, lat=lat)
    location = LocationInfo(latitude=lat, longitude=lon)
    tzone = pytz.timezone(timezone_name)

    if True:
        start_date = datetime(2026, 1, 1)  # Example start date
        end_date = start_date + timedelta(days=730)  # 2 years later

        # Loop from start date to end date
        current_date = start_date
        while current_date <= end_date:
            result = conn.execute("SELECT * FROM tide where DATE(date_local) = '"+str(current_date.strftime("%Y-%m-%d"))+"' and station_id = '"+str(station_id)+"' limit 1")
            rows = result.fetchall()
            num_rows = len(rows)
            if num_rows >0:
                s = sun(location.observer, date=current_date)
                sunrise_utc = s['sunrise'].astimezone(tzone)
                sunset_utc = s['sunset'].astimezone(tzone)
                sunrise_time = sunrise_utc.strftime('%I:%M %p')
                sunset_time = sunset_utc.strftime('%I:%M %p')
                #print(sunrise_time,sunset_time)

                update_query = "UPDATE tide SET sunrise = ?, sunset = ? WHERE DATE(date_local) = ? AND station_id = ?"
                #new_value = "new_value"  # Replace with your actual value to update
                cur = conn.cursor()
                cur.execute(update_query, (sunrise_time,sunset_time, current_date.strftime("%Y-%m-%d"), station_id))
                conn.commit()
                print(station_id)
            current_date += timedelta(days=1)  # Increment by 1 day

sys.exit()

# Loop through the rows of the DataFrame
for index, row in df.iterrows():
    station_id = row['AACCode']
    lat = row['Lat']
    lon = row['Long']
    timezone_name = tf.timezone_at(lng=lon, lat=lat)
    location = LocationInfo(latitude=lat, longitude=lon)
    tzone = pytz.timezone(timezone_name)

    if True:
        start_date = datetime(2024, 1, 1)  # Example start date
        end_date = start_date + timedelta(days=730)  # 2 years later

        # Loop from start date to end date
        current_date = start_date
        while current_date <= end_date:
            result = conn.execute("SELECT * FROM tide where DATE(date_local) = '"+str(current_date.strftime("%Y-%m-%d"))+"' and station_id = '"+str(station_id)+"' limit 1")
            rows = result.fetchall()
            num_rows = len(rows)
            if num_rows >0:
                s = sun(location.observer, date=current_date)
                sunrise_utc = s['sunrise'].astimezone(tzone)
                sunset_utc = s['sunset'].astimezone(tzone)
                sunrise_time = sunrise_utc.strftime('%I:%M %p')
                sunset_time = sunset_utc.strftime('%I:%M %p')
                #print(sunrise_time,sunset_time)

                update_query = "UPDATE tide SET sunrise = ?, sunset = ? WHERE DATE(date_local) = ? AND station_id = ?"
                #new_value = "new_value"  # Replace with your actual value to update
                cur = conn.cursor()
                cur.execute(update_query, (sunrise_time,sunset_time, current_date.strftime("%Y-%m-%d"), station_id))
                conn.commit()
                print(station_id)
            current_date += timedelta(days=1)  # Increment by 1 day
