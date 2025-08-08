import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Tải bộ dữ liệu
df = pd.read_csv('cars-by-country-2025.csv')

# Sắp xếp dữ liệu theo cột 'CarsBy1000People' giảm dần và lấy 10 hàng đầu tiên
top_10_countries = df.sort_values(by='CarsBy1000People', ascending=False).head(10)

# Thiết lập kích thước cho biểu đồ
plt.figure(figsize=(12, 8))

# Sử dụng seaborn để vẽ biểu đồ cột với màu sắc đẹp hơn
sns.barplot(x='country', y='CarsBy1000People', data=top_10_countries, palette='viridis')

# Thêm tiêu đề và nhãn cho các trục
plt.title('Top 10 Quốc Gia có Lượng Ô tô trên 1000 Dân Cao Nhất', fontsize=16)
plt.xlabel('Quốc gia', fontsize=12)
plt.ylabel('Số lượng ô tô trên 1000 dân', fontsize=12)

# Xoay nhãn ở trục X để các tên quốc gia không bị chồng chéo
plt.xticks(rotation=45, ha='right')

# Tự động điều chỉnh để các thành phần của biểu đồ vừa vặn
plt.tight_layout()

# Lưu biểu đồ thành một tệp ảnh
plt.savefig('top_10_cars_by_1000_people.png')