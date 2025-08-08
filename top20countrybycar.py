import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Tải bộ dữ liệu
df = pd.read_csv('cars-by-country-2025.csv')

# Sắp xếp dữ liệu theo cột 'CarsByCountryTotal' giảm dần và lấy 20 hàng đầu tiên
top_20_total_cars = df.sort_values(by='CarsByCountryTotal', ascending=False).head(20)

# Chuyển đổi cột 'CarsByCountryTotal' sang đơn vị triệu để biểu đồ dễ đọc hơn
top_20_total_cars['CarsInMillions'] = top_20_total_cars['CarsByCountryTotal'] / 1_000_000

# Thiết lập kích thước cho biểu đồ
plt.figure(figsize=(15, 10))

# Sử dụng seaborn để vẽ biểu đồ cột
ax = sns.barplot(x='country', y='CarsInMillions', data=top_20_total_cars, palette='plasma')

# Thêm tiêu đề và nhãn cho các trục
plt.title('Top 20 Quốc Gia có Tổng Lượng Ô tô Lớn Nhất', fontsize=18)
plt.xlabel('Quốc gia', fontsize=14)
plt.ylabel('Tổng lượng ô tô (triệu)', fontsize=14)

# Xoay nhãn trục x để dễ đọc hơn
plt.xticks(rotation=45, ha='right')

# Thêm nhãn số liệu trên mỗi cột để hiển thị giá trị chính xác
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}', (p.get_x() + p.get_width() / 2., p.get_height()),
                ha='center', va='center', fontsize=10, color='black', xytext=(0, 5),
                textcoords='offset points')

# Tự động điều chỉnh bố cục
plt.tight_layout()

# Lưu biểu đồ thành tệp hình ảnh
plt.savefig('top_20_total_cars.png')