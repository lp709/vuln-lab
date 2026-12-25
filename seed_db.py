import sqlite3

"""
Este arquivo serve para insersir os usuarios no banco de dados { database.db }

"""

connection = sqlite3.connect("database.db")
cursor = connection.cursor()

cursor.execute("""
	INSERT INTO users(username, password, role)
	VALUES('user123','123user','user'),
	      ('francisco','333','user')
		""")

connection.commit()
connection.close()

