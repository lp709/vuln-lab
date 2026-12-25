import sqlite3

"""
Este arquivo serve para insersir os usuarios no banco de dados { database.db }

"""

connection = sqlite3.connect("database.db")
cursor = connection.cursor()


cursor.execute("""
	INSERT INTO users(username,password,role)
	VALUES('Leandro','leandro11','user')
	""")


connection.commit()
connection.close()

print("User inseridos com sucesso")
