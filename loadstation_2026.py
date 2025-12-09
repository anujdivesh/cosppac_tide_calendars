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



database = r"/Users/anujdivesh/Desktop/mac_backup/python/tides/latest/tidal.db"
conn = create_connection(database)


sid= ['INT_TP001', 'WA_TP009', 'INT_TP003', 'INT_TP004', 'INT_TP002', 'INT_TP005','INT_TP056','INT_TP055', 'INT_TP006', 'INT_TP007', 'NSW_TP005',\
'INT_TP024', 'INT_TP023', 'INT_TP050', 'INT_TP051','INT_TP025','INT_TP026','INT_TP049','INT_TP027','INT_TP022',\
'INT_TP015','INT_TP019',\
'INT_TP052','INT_TP009','INT_TP053','INT_TP054','INT_TP058','INT_EB066','INT_TP060','INT_TP061','INT_TP062','INT_TP063','INT_TP064',\
'INT_TP065','INT_TP066','INT_TP068','INT_TP067','INT_TP074','INT_TP072','INT_TP073','INT_TP069','INT_TP070','INT_TP071']

country = ['COK', 'CXR','FJI','FJI','FSM','KIR','KIR','KIR','MHL','NRU','NFK', 'NIUE','SLB','SLB','SLB', 'TON','TUV','VUT','VUT','WSM', \
'PNG','PNG','FJI','PALAU','TON','TUV','COK','MHL','TUV','TUV','TUV','TUV','TUV','VUT','VUT','FJI','WSM','FJI',\
'TUV','TUV','TON','TON','TON']


name = ['Rarotonga (Avarua Harbour)', 'Christmas Island,', 'Lautoka', 'Suva', 'Pohnpei',\
 'Tarawa (Betio)', 'Kiritimati','Kanton','Majuro', 'Nauru', 'Norfolk Island', 'Niue', 'Honiara', 'Lata Wharf', 'Tarekukure Wharf', "Nuku'Alofa",\
  'Funafuti', 'Luganville Wharf', 'Port Villa', 'Apia','Lombrum','Port Moresby','Natovi Wharf','Malakal Harbour','Neiafu','Vaitupu','Penrhyn','Ebeye Island']

ext = ('txt')
col = ['short_date', 'high_low', 'time', 'height', 'local_text', 'local_datetime', 'utc_text', 'utc_datetime', 'moon']
for files in os.listdir("."):
    if files.endswith(ext):
        fa = files.split(".")
        fb = fa[0].split("_")
        filename = fb[1]+"_"+fb[2]
        cont = ""
        st_name = ""
        for idx, val in enumerate(sid):
            if val == filename:
                cont = country[idx]

        df = pd.read_csv(files, names=col)
        for index, row in df.iterrows():
            short_date = row['short_date']
            high_low = row['high_low']
            time = row['time']
            height = row['height']
            un_l_d = row['local_datetime']
            un_utc_d = row['utc_datetime']
            u_moon = row['moon']
            if high_low.strip() != "":
                x = un_l_d.split("T")
                p = x[1].split("+")
                local = x[0]+" "+p[0]

                a = un_utc_d.split("T")
                b = a[1].split("+")
                utc = a[0]+" "+b[0]
                moon = ""
                if u_moon == "nan" or u_moon == 'no' or pd.isnull(u_moon):
                    moon = "N"
                else:
                    c = u_moon.split(" ")
                    d = c[0].split("/")
                    e = d[1].split(".")
                    moon = e[0]

                project = (filename, high_low, time, height, local, moon)
                project_id = create_project(conn, project)
                print(project_id)
