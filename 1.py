import pandas as pd

# Tải bộ dữ liệu từ tệp CSV vào một DataFrame của pandas
df = pd.read_csv('cars-by-country-2025.csv')

# Hiển thị 5 dòng đầu tiên của DataFrame
print("Đầu tiên là 5 dòng đầu của dữ liệu:")
print(df.head())

# Hiển thị thông tin tổng quan về DataFrame, bao gồm kiểu dữ liệu của mỗi cột và các giá trị không rỗng
print("\nĐây là thông tin về bộ dữ liệu:")
df.info()

# Hiển thị bản tóm tắt thống kê cho các cột số (như trung bình, độ lệch chuẩn, min, max, v.v.)
print("\nĐây là bản tóm tắt thống kê của dữ liệu:")
print(df.describe())