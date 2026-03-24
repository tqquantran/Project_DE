import pandas as pd
from sqlalchemy import create_engine
import json
import os
import glob

def get_latest_file(path):
    # Tìm tất cả các file có đuôi .csv trong thư mục data
    list_of_files = glob.glob(f'{path}/*.csv') 
    if not list_of_files:
        return None
    # Trả về file có thời gian tạo muộn nhất
    latest_file = max(list_of_files, key=os.path.getctime)
    return latest_file

def load_data():
    try:
        csv_file = get_latest_file('Processed')

        df = pd.read_csv(csv_file)
        
        # Tạo chuỗi kết nối (Connection String)
        # Định dạng: postgresql://user:password@localhost:port/database_name
        conn_string = 'postgresql://nhom11:nhom11_de@localhost:5432/weather_db'
        engine = create_engine(conn_string)

        # Đẩy dữ liệu vào bảng có tên là 'weather_history'
        # if_exists='append': Nếu bảng đã có dữ liệu, nó sẽ ghi thêm vào cuối
        df.to_sql('weather_history', engine, if_exists='append', index=False)

        print("--- CHÚC MỪNG! Đã nạp dữ liệu vào Postgres thành công ---")
        print(f"Số dòng đã nạp: {len(df)}")

    except Exception as e:
        print(f"Lỗi khi nạp dữ liệu: {e}")

if __name__ == "__main__":
    load_data()