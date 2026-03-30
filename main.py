import weather_check
api_key = "f4f748f30fc2fb51883f0ca42be1c914"
city = "Colombo"

if __name__ == "__main__" : 
    print ("Starting the dynamic wallpaper")
    weather = weather_check.Weather_check(city , api_key , 1)
    weather.start()
    weather.join()