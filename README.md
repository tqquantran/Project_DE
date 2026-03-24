# Project_DE
Weather ETL Pipeline
Dự án lấy dữ liệu thời tiết tự động từ Open-Meteo API và lưu vào PostgreSQL.

Công nghệ sử dụng
Python (Pandas, SQLAlchemy, Requests)

Docker (PostgreSQL)

Cách chạy
Tải về: 
git clone https://github.com/USER_CUA_BAN/weather-data-pipeline.git
cd weather-data-pipeline

Cài đặt thư viện: pip install -r requirements.txt

Chạy Docker: docker-compose up -d

Chạy Pipeline: python main.py

Chạy thử trong docker 
docker exec -it weather-db psql -U nhom11 -d weather_db
