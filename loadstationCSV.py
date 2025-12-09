import os
from pathlib import Path
import pandas as pd
import numpy as np
import math
import sqlite3
from sqlite3 import Error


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


def create_project(conn, project):
    """
    Create a new project into the projects table
    :param conn:
    :param project:
    :return: project id
    """
    sql = ''' INSERT INTO tide(station_id,high_low,time,height, date_local, moon)
              VALUES(?,?,?,?,?,?) '''
    cur = conn.cursor()
    cur.execute(sql, project)
    conn.commit()
    return cur.lastrowid



database = r"/home/anuj/Desktop/spc/jica_aws/tide_extract/latest/tidal.db"
conn = create_connection(database)

col = ['dt','hs','tp','tm','dm','dp']
df = pd.read_csv('ebeye2023.csv', delimiter = ",")
print(df.head())
for idx, row in df.iterrows():
    station = 'INT_EB066'
    hl = df.loc[idx,'instance']
    height = '%.2f m' % df.loc[idx,'element']
    ampm = df.loc[idx,'AM/PM']
    local = df.loc[idx,'time-local']
    moon = df.loc[idx,'moon']
    project = (station, hl, ampm, height, local, moon)
    project_id = create_project(conn, project)
    print(project_id)
"""
project = (filename, high_low, time, height, local, moon)
                project_id = create_project(conn, project)
                print(project_id)
"""