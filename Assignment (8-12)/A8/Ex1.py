import mysql.connector

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    database="flight_game",
    user="root",          # change this
    password="nam20012007",  # change this
    autocommit=True
)

def get_airport(icao):
    cursor = connection.cursor()
    cursor.execute("SELECT name, municipality FROM airport WHERE ident = %s", (icao,))
    return cursor.fetchone()   # one row, or None if not found

icao = input("Enter the ICAO code: ").upper()
result = get_airport(icao)

if result:
    print(f"Airport name: {result[0]}")
    print(f"Municipality: {result[1]}")
else:
    print("No airport found with that ICAO code.")