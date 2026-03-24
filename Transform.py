import pandas as pd
import json
import os
import glob

def transform_weather(input_folder="Data", output_folder="Processed"):
    # 1. Tạo thư mục đầu ra nếu chưa có
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 2. Tìm file JSON mới nhất trong thư mục Data
    list_of_files = glob.glob(f'{input_folder}/*.json')
    if not list_of_files:
        print("Không tìm thấy file JSON nào!")
        return

    latest_file = max(list_of_files, key=os.path.getctime)
    print(f"Đang xử lý file: {latest_file}")

    # 3. Đọc dữ liệu JSON
    with open(latest_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 4. Trích xuất dữ liệu hourly (dữ liệu theo giờ)
    # Open-Meteo trả về cấu trúc: {"hourly": {"time": [...], "temperature_2m": [...]}}
    hourly_data = data.get('hourly', {})
    
    if not hourly_data:
        print("Dữ liệu không chứa thông tin dự báo theo giờ.")
        return

    # 5. Tạo DataFrame từ dictionary
    df = pd.DataFrame(hourly_data)

    # 6. Làm đẹp dữ liệu
    # Đổi tên cột cho dễ hiểu
    df.columns = ['Thời gian','Mưa','Độ ẩm', 'Nhiệt độ (C)']
    
    # Chuyển cột thời gian về định dạng datetime của Python để dễ đọc
    df['Thời gian'] = pd.to_datetime(df['Thời gian'])
    
    # Định dạng lại hiển thị (VD: 2024-05-20 08:00)
    df['Thời gian'] = df['Thời gian'].dt.strftime('%Y-%m-%d %H:%M')
    #xóa các dòng thiếu (nếu có)
    df = df.dropna()
    # 7. Lưu thành file CSV
    output_filename = os.path.basename(latest_file).replace('.json', '.csv')
    output_path = os.path.join(output_folder, output_filename)
    
    df.to_csv(output_path, index=False, encoding='utf-8-sig') # utf-8-sig để mở Excel không lỗi font
    print(f"--- Chuyển đổi thành công! File lưu tại: {output_path} ---")
    print(df.head()) # Xem thử 5 dòng đầu tiên

if __name__ == "__main__":
    transform_weather()