from flask import Flask, jsonify
import math

app = Flask(__name__)
app.json.sort_keys = False


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    limit = math.isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True


@app.route("/prime_number/<int:number>", methods=["GET"])
def prime_number(number: int):
    return jsonify({"Number": number, "isPrime": is_prime(number)})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)