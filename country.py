import sqlite3
from sqlite3 import Error

country_code = ['CK', 'FJ', 'FJ', 'FM','KI','KI','KI','MH','NR','NF','NU','SB','SB','SB','TO','TV','VU', 'VU','WS','PNG','PNG', \
'FJ','PW','TO','TV','CK','MH']


sid= ['INT_TP001', 'INT_TP003', 'INT_TP004', 'INT_TP002', 'INT_TP005','INT_TP056','INT_TP055', 'INT_TP006', 'INT_TP007', 'NSW_TP005',\
'INT_TP024', 'INT_TP023', 'INT_TP050', 'INT_TP051','INT_TP025','INT_TP026','INT_TP049','INT_TP027','INT_TP022',\
'INT_TP015','INT_TP019',\
'INT_TP052','INT_TP009','INT_TP053','INT_TP054','INT_TP058','INT_EB066']

country = ['Cook Islands', 'Fiji Islands', 'Fiji Islands', 'Federated States of Micronesia'\
, 'Kiribati','Kiribati','Kiribati', 'Marshall Islands', 'Nauru', 'Norfolk Island', 'Niue Island', 'Solomon Islands', 'Solomon Islands', 'Solomon Islands',\
     'Tonga', 'Tuvalu', 'Vanuatu', 'Vanuatu', 'Samoa', 'Papua New Guinea', 'Papua New Guinea','Fiji Islands','Palau','Tonga','Tuvalu',\
     'Cook Islands','Marshall Island']


name = ['Rarotonga (Avarua Harbour)', 'Lautoka', 'Suva', 'Pohnpei',\
 'Tarawa (Betio)', 'Kiritimati','Kanton','Majuro', 'Nauru', 'Norfolk Island', 'Niue', 'Honiara', 'Lata Wharf', 'Tarekukure Wharf', "Nuku'Alofa",\
  'Funafuti', 'Luganville Wharf', 'Port Villa', 'Apia','Lombrum','Port Moresby','Natovi Wharf','Malakal Harbour','Neiafu','Vaitupu','Penrhyn','Ebeye Island']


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
    sql = ''' INSERT INTO country_mapper(country_name,country_code,station_id,station_name,timezone,lat,lon,status)
              VALUES(?,?,?,?,?,?,?,?) '''
    cur = conn.cursor()
    cur.execute(sql, project)
    conn.commit()
    return cur.lastrowid



database = r"/Users/anujdivesh/Desktop/python/tides/latest/tidal.db"

    # create a database connection
conn = create_connection(database)
"""
incr = 0
for x in country:
    project = (country[incr], country_code[incr], sid[incr], name[incr])
    print(project)
    #project_id = create_project(conn, project)
    #print(project_id)
    incr+=1
"""
arr=[[1,"Cook Islands","CK","INT_TP001","Rarotonga","-10",-159.784777777778, -21.20475],
[2,"Fiji Islands","FJ","INT_TP003","Lautoka","+12",177.438111111111, -17.6053055555556],
[3,"Fiji Islands","FJ","INT_TP004","Suva","+12",178.423555555556, -18.1341944444444],
[4,"Fiji Islands","FJ","INT_TP052","Natovi Wharf","+12",178.586683333333, -17.6746694444444],
[5,"Federated States of Micronesia","FM","INT_TP002","Pohnpei","+11",158.243333333333, 6.98666666666667],
[6,"Kiribati","KI","INT_TP005","Tarawa (Betio)","+12",172.933, 1.36505555555556],
[7,"Marshall Islands","MH","INT_TP006","Majuro","+12",171.372805555556, 7.10602777777778],
[8,"Nauru","NR","INT_TP007","Nauru","+12",166.910055555556, -0.531722222222222],
[9,"Niue Island","NU","INT_TP024","Niue","-11",-169.916666666667, -19.0333333333333],
[10,"Solomon Islands","SB","INT_TP023","Honiara","+11",159.955361111111, -9.42891666666667],
[11,"Solomon Islands","SB","INT_TP050","Lata Wharf","+11",165.802, -10.7209],
[12,"Solomon Islands","SB","INT_TP051","Tarekukure Wharf","+11",156.4087, -6.6929],
[13,"Tonga","TO","INT_TP025","Nuku'Alofa","+13",-175.180694444444, -21.1368055555556],
[14,"Tuvalu","TV","INT_TP026","Funafuti","+12",179.195166666667, -8.50247222222222],
[15,"Vanuatu","VU","INT_TP049","Luganville Wharf","+11",167.1886, -15.5156],
[16,"Vanuatu","VU","INT_TP027","Port Villa","+11",168.292777777778, -17.7613888888889],
[17,"Samoa","WS","INT_TP022","Apia","+13",-171.761305555556, -13.8267777777778],
[18,"Papua New Guinea","PNG","INT_TP015","Lombrum","+10",147.375277777778, -2.03666666666667],
[19,"Papua New Guinea","PNG","INT_TP019","Port Moresby","+10",147.139166666667, -9.47833333333333],
[20,"Kiribati","KI","INT_TP056","Kiritimati","+14",157.4667, 1.9833],
[21,"Kiribati","KI","INT_TP055","Kanton","+13",171.7167, 2.8167],
[22,"Palau","PW","INT_TP009","Malakal Harbour","+9",134.466666666667, 7.33333333333333],
[23,"Tonga","TO","INT_TP053","Neiafu","+13",-173.983333, -18.666667],
[24,"Tuvalu","TV","INT_TP054","Vaitupu","+12",188.6833, -7.4833],
[25,"Marshall Islands","MH","INT_EB066","Ebeye Island","+12",167.73333, 8.78333],
[26,"Cook Islands","CK","INT_TP058","Penrhyn","-10",-158.053, -8.977],
[27,"Norfolk Island","NF","NSW_TP005","Norfolk Island","+11",167.9533, -29.0584],
]

for x in arr:
    project = (x[1], x[2], x[3],x[4],x[5],x[7],x[6],'Y')
    project_id = create_project(conn, project)
    print(project_id)
    print(project)