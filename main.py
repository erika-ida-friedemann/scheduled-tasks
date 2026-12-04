import requests
import os
import datetime as dt
import smtplib
import random

my_email = os.environ.get("MY_EMAIL")
password = os.environ.get("EMAIL_PASSWORD")

MY_LAT = 53.5511
MY_LONG = 9.9937

OWM_endpoint = "http://api.openweathermap.org/data/2.5/forecast"
api_key = os.environ.get("OWM_APY_KEY")
weather_params = {"appid": api_key ,
              "lat": MY_LAT,
              "lon": MY_LONG,
              "cnt": 4
                  }

response = requests.get(url= OWM_endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()

print(weather_data)

will_rain = False

for i in range(0,4):
    id = weather_data["list"][i]["weather"][0]["id"]
    if int(id) < 700:
        will_rain = True

if will_rain:
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email,
                            to_addrs="magpie1058@gmail.com",
                            msg=f"Subject:It's rainy.\n\nBring an umbrella.")



