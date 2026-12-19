from flask import Flask, jsonify
import pymysql

app = Flask(__name__)
app.json.sort_keys = False

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "database": "flight_game",
    "user": "root",
    "password": "nam20012007",
    "cursorclass": pymysql.cursors.DictCursor,
}


def get_airport_by_icao(icao: str):
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT ident, name, municipality FROM airport WHERE ident = %s",
                (icao,),
            )
            return cursor.fetchone()
    finally:
        conn.close()


@app.route("/airport/<icao>", methods=["GET"])
def airport_lookup(icao: str):
    code = icao.strip().upper()
    row = get_airport_by_icao(code)
    if row is None:
        return jsonify({"error": "Airport not found", "ICAO": code}), 404
    return jsonify(
        {
            "ICAO": row["ident"],
            "Name": row["name"],
            "Location": row["municipality"],
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)