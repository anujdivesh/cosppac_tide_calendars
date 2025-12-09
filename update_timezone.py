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
cur.execute("SELECT * FROM tide")

rows = cur.fetchall()

for row in rows:
    value = row[5]
    newdatetime = value[:19]
    idx = row[0]
    sql = ''' UPDATE tide set date_local = ? where id = ? '''
    cur = conn.cursor()
    cur.execute(sql, (newdatetime, idx))
    conn.commit()
    print(idx)
