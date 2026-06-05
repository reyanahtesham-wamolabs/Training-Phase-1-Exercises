import requests
from concurrent.futures import ThreadPoolExecutor

key="94ccc56146eff66244bb23fb10102293"
url = f"https://api.openweathermap.org/data/2.5/weather?lat={31.5204}&lon={74.3587}&unit=metric&appid={key}"
areaArr=[[31,74],[32,74],[32,75],[33,76],[31,76],[35,74]]



def fetch_data(lat,lon):
    response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&unit=metric&appid={key}")
    
    if response.status_code == 200:
        data = response.json()
        print(data["main"]["temp"])
        print(data["name"])
    else:
        print(f"Error: {response.status_code}")

def func(arr):
    fetch_data(arr[0],arr[1])


#fetch_data(url)
with ThreadPoolExecutor(max_workers=6) as executor:
    executor.map(func, areaArr)

