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

database = r"/Users/anujdivesh/Desktop/python/tides/latest/tidal.db"

    # create a database connection
conn = create_connection(database)

cur = conn.cursor()
cur.execute("select DISTINCT strftime('%m', date_local) || '_' || strftime('%Y', date_local) as 'year' from tide")
rows = cur.fetchall()


for row in rows:
    value = row[0]
    val_split = value.split("_")
    month = val_split[0]
    year = val_split[1]
    cur.execute("select id,moon,date_local,high_low,height,  strftime('%m', date_local) as 'monthly', station_id from tide  where strftime('%m', date_local) = ? and strftime('%Y', date_local) = ? order by date_local asc", (month,year))
    data = cur.fetchall()
    minn = 1000
    maxx = -1000
    min_arr = []
    max_arr = []

    for idx in data:
        height = idx[4]
        height = height[:-2]
        if float(height) > float(maxx):
            maxx = height
            max_arr.append(idx)
        if float(height) < float(minn):
            minn = height
            min_arr.append(idx)
    print(minn, maxx)
    print(max_arr[-1])
    print(min_arr[-1])




"""
for row in rows:
    value = row[5]
    newdatetime = value[:19]
    idx = row[0]
    sql = ''' UPDATE tide set date_local = ? where id = ? '''
    cur = conn.cursor()
    cur.execute(sql, (newdatetime, idx))
    conn.commit()
    print(idx)
"""
