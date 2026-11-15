import mysql.connector

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    database="flight_game",
    user="root",          # change this
    password="nam20012007",  # change this
    autocommit=True
)

def get_airport_types(area_code):
    cursor = connection.cursor()
    sql = """SELECT type, COUNT(*)
             FROM airport
             WHERE iso_country = %s
             GROUP BY type
             ORDER BY type"""
    cursor.execute(sql, (area_code,))
    return cursor.fetchall()   # list of rows

area_code = input("Enter the area code (e.g. FI): ").upper()
rows = get_airport_types(area_code)

if rows:
    for airport_type, amount in rows:
        print(f"{airport_type}: {amount}")
else:
    print("No airports found for that area code.")