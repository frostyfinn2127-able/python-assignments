
import requests

API_KEY = "788fabd92c5a9ba681b99253ce301098"

URL = "https://api.openweathermap.org/data/2.5/weather"

if API_KEY == "PASTE_YOUR_API_KEY_HERE":
    print("You didn't paste API key into weather.py.")
else:
    city = input("Enter city's name: ").strip()

    if city == "":
        print("You didn't paste city name.")
    else:

        params = {
            "q": city,
            "appid": API_KEY
        }

        try:

            response = requests.get(URL, params=params, timeout=10)

            if response.status_code == 200:
                data = response.json()

                description = data["weather"][0]["description"]


                kelvin = data["main"]["temp"]


                celsius = kelvin - 273.15


                print("Current weather " + data["name"] + ": " + description)
                print(f"Temperature: {celsius:.1f} °C")
            else:

                print("Cannot get data for \"" + city + "\" (code error " + str(response.status_code) + ").")

        except requests.exceptions.RequestException as error:
            print("Error when connect:", error)
