import requests
import json
import pandas as pd
import os
from datetime import datetime

def fetch_weather_data():
    lat = 10.823 
    lon = 106.6296
    # https://api.open-meteo.com/v1/forecast?latitude=10.823&longitude=106.6296%current_weather=true&hourly=rain,relative_humidity_2m,temperature_2m&timezone=auto
    # Đã thêm tham số &current_weather=true vào URL
    # url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&hourly=temperature_2m&timezone=auto"
    url = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&hourly=rain,relative_humidity_2m,temperature_2m&timezone=auto'
    try:
        response = requests.get(url)
        response.raise_for_status() 
        data = response.json()
        print("--- Lấy dữ liệu thành công! ---")
        return data
    except requests.exceptions.RequestException as e:
        print(f"Lỗi khi gọi API: {e}")
        return None


def save_raw_data(data, folder="Data"):
    # Tạo thư mục nếu chưa có
    if not os.path.exists(folder):
        os.makedirs(folder)
    
    # Tạo tên file theo thời gian để không bị ghi đè
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{folder}/weather_{timestamp}.json"
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4) 
    
    print(f"Dữ liệu đã được lưu vào: {filename}")

def extract_data():
    raw_data = fetch_weather_data()  
    if raw_data:
        save_raw_data(raw_data)
    else:
        print("Có lỗi xảy ra khi cào dữ liệu nên không thể lưu, hãy thử lại sau")