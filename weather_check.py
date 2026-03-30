from threading import Thread
import requests
import json
import time

class Weather_check(Thread) :
    

    def __init__(self , city , api_key , delay = 5 ) : 
        super(Weather_check , self).__init__()
        self.city  = city 
        self.api_key = api_key
        self.delay = delay

    def run (self) :
        while True :  
            weather = self.__get_weather_report(self.city , self.api_key)
            print(weather)
            time.sleep(self.delay)

    def __get_weather_report (self , city , api_key):
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        response = requests.get(url)
        if response.status_code == 200 :
            json_content =  response.json()
            weather = json_content["weather"]
            if weather :
                return weather[0]