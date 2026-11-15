import mysql.connector

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    database="flight_game",
    user="root",          # change this
    password="nam20012007",  # change this
    autocommit=True
)

from geopy import distance

def get_coordinates(icao):
    cursor = connection.cursor()
    cursor.execute("SELECT latitude_deg, longitude_deg FROM airport WHERE ident = %s", (icao,))
    return cursor.fetchone()   # (latitude, longitude) or None

icao1 = input("Enter the first ICAO code: ").upper()
icao2 = input("Enter the second ICAO code: ").upper()

coords1 = get_coordinates(icao1)
coords2 = get_coordinates(icao2)

if coords1 and coords2:
    km = distance.distance(coords1, coords2).km
    print(f"The distance is {km:.2f} km.")
else:
    print("One or both ICAO codes were not found.")