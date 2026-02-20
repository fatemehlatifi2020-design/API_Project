import sqlite3
conn=sqlite3.connect("cinema.db")
cursor=conn.cursor()
sql_query='''CREATE TABLE IF NOT EXISTS movie(
id INTEGER PRIMARY KEY AUTOINCREMENT,
movie_name TEXT,
date_release TEXT,
actor_numbers INTEGER,
budjet REAL,
director TEXT
)
'''
cursor.execute(sql_query)
conn.commit()
def insert_record(movie_name, date_release,actor_numbers, budjet, director):
    query='''INSERT INTO movie(movie_name, date_release,actor_numbers, budjet, director)
    values(?,?,?,?,?)'''
    cursor.execute(query,(movie_name, date_release,actor_numbers, budjet, director))
    conn.commit()
#insert_record("PopFiction",'2009',50,'$1.5', "Mel Gipson")
#insert_record("Seperation", '2012', 150,'$0.5', "Farhadi")
def select_all_records():
    query='''select*FROM movie
        '''
    result=cursor.execute(query,(id,))
    return result.fetchall()
def select_by_id(id):
    query='''select*FROM movie WHERE id=?
        '''
    result=cursor.execute(query,(id,))
    return result.fetchone()
print(select_by_id(2))
def update_record(id,movie_name, date_release):
    query=''' UPDATE movie SET movie_name=?,
    date_release=?WHERE id=?
    '''
    cursor.execute(query,(movie_name,date_release,id))
    conn.commit()
update_record(2,"OPEN HIMER","2024")
print(select_by_id(2))
def delete_by_id(id):
    query=''' DELETE FROM movie WHERE id=?'''
    cursor.execute(query,(id,))
    conn.commit()
delete_by_id(1)
print(select_all_records())


