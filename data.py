
'''import sqlite3 as sq 
con=sq.connect("mydata.ab")
cur=con.cursor()
cur.execute("create table student2 (id int,name text)")
con.commit()
con.close()

'''
import sqlite3 as sq 
con=sq.connect("mydata.ab")
cur=con.cursor()
cur.execute("insert into student2 (id,name) values (?,?)",(1,'hello'))
con.commit()
con.close()
