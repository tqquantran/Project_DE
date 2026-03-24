from Extract import fetch_weather_data
from Transform import transform_weather
from Load import load_data

def run_pipeline():
    print("--- Bắt đầu quy trình ETL ---")
    # 1. Extract
    raw = fetch_weather_data()
    # 2. Transform 
    transform_weather() 
    # 3. Load
    load_data()
    print("--- Quy trình hoàn tất! ---")

if __name__ == "__main__":
    run_pipeline()