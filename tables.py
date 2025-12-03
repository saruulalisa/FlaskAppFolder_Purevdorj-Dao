import sqlite3

conn = sqlite3.connect("celebrities.db")
cursor = conn.cursor()

sql = "create table celebs(celebID integer PRIMARY KEY, firstname text, lastname text, age integer, email text, photo text, bio text)"
cursor.execute(sql)

sql = "create table members(memberID integer PRIMARY KEY, firstname text, lastname text, age integer, email text, bio text)"
cursor.execute(sql)

conn.commit()
conn.close()
