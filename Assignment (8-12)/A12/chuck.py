import requests

URL = "https://api.chucknorris.io/jokes/random"

try:

    response = requests.get(URL, timeout=10)


    if response.status_code == 200:

        data = response.json()


        print(data["value"])
    else:
        print("Cannot get the joke (code error " + str(response.status_code) + ").")

except requests.exceptions.RequestException as error:

    print("Error when connect:", error)

