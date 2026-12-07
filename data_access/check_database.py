from connection import get_connection

connection=get_connection()
cursor=connection.cursor()

query="""
    SELECT name 
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name

"""

cursor.execute(query)
tables=cursor.fetchall()

for table in tables:
    table_name=table[0]
    print(f"Table: {table_name}")

    cursor.execute(f"PRAGMA table_info({table_name})")
    columns=cursor.fetchall()

    for col in columns:
        print(f"{col[1]} - {col[2]}")

connection.close()
