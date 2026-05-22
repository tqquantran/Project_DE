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
        print("--- Đang kiểm tra các dòng trùng lặp trong SQL ---")
        csv_file = get_latest_file('Processed')
        df = pd.read_csv(csv_file)
        # Tạo chuỗi kết nối (Connection String)

        # Định dạng: postgresql://user:password@localhost:port/database_name

        conn_string = 'postgresql://nhom11:nhom11_de@localhost:5432/weather_db'

        engine = create_engine(conn_string)

        # Lấy cột trong sql so với cột mới xem có trùng không, nếu trùng thì xóa
        # Tên cột có dấu, khoảng trắng thì thêm nháy kép
        query = 'SELECT "Thời gian" FROM weather_history'
        df_sql = pd.read_sql(query, engine)
        df_sql['Thời gian'] = pd.to_datetime(df_sql['Thời gian'],format='mixed')
        df['Thời gian'] = pd.to_datetime(df['Thời gian'],format='mixed')
        mask = df['Thời gian'].isin(df_sql['Thời gian'])
        df_new = df[~mask]
        df_new = df_new.dropna()
        df_new
        # Đẩy dữ liệu vào bảng có tên là 'weather_history'
        # if_exists='append': Nếu bảng đã có dữ liệu, nó sẽ ghi thêm vào cuối
        if not df_new.empty:
            df_new.to_sql('weather_history', engine, if_exists='append', index=False)
            print("--- CHÚC MỪNG! Đã nạp dữ liệu vào Postgres thành công ---")
        else:
            print("--- Thông báo: Không có dữ liệu mới để nạp ---")
        print(f"Số dòng thu về từ API: {len(df)}")
        print(f"Số dòng mới được thêm: {len(df_new)}")
        print(f"Số dòng bị bỏ qua do trùng: {len(df) - len(df_new)}")
    except Exception as e:
        print(f"Lỗi khi nạp dữ liệu: {e}")
        print("Hãy thử lại sau và khởi động Docker")
if __name__ == "__main__":
        load_data() 
