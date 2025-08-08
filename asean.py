import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('cars-by-country-2025.csv')

# List of Southeast Asian countries from the search result
sea_countries = [
    'Thailand', 'Myanmar', 'Laos', 'Cambodia', 'Vietnam',
    'Singapore', 'Indonesia', 'Malaysia', 'Brunei', 'Philippines',
    'Timor-Leste' # Note: Timor-Leste might not be in the dataset, but we include it for completeness.
]

# Filter the DataFrame to include only Southeast Asian countries
df_sea = df[df['country'].isin(sea_countries)].copy()

# --- Chart 1: Cars By 1000 People ---
plt.figure(figsize=(12, 7))
# Sort by the value for better visualization
df_sea_sorted_by_1000 = df_sea.sort_values('CarsBy1000People', ascending=False)
sns.barplot(x='CarsBy1000People', y='country', data=df_sea_sorted_by_1000, palette='viridis')
plt.title('So sánh Lượng Ô tô trên 1000 Dân tại Đông Nam Á', fontsize=16)
plt.xlabel('Số lượng ô tô trên 1000 dân', fontsize=12)
plt.ylabel('Quốc gia', fontsize=12)
plt.tight_layout()
# Add data labels
for index, value in enumerate(df_sea_sorted_by_1000['CarsBy1000People']):
    plt.text(value, index, f' {value}', va='center')
plt.savefig('sea_cars_per_1000_people.png')

# --- Chart 2: Total Cars By Country ---
plt.figure(figsize=(12, 7))
# Convert to millions for readability
df_sea['CarsInMillions'] = df_sea['CarsByCountryTotal'] / 1_000_000
# Sort by the value for better visualization
df_sea_sorted_by_total = df_sea.sort_values('CarsByCountryTotal', ascending=False)
sns.barplot(x='CarsInMillions', y='country', data=df_sea_sorted_by_total, palette='plasma')
plt.title('So sánh Tổng Lượng Ô tô tại Đông Nam Á', fontsize=16)
plt.xlabel('Tổng lượng ô tô (triệu)', fontsize=12)
plt.ylabel('Quốc gia', fontsize=12)
plt.tight_layout()
# Add data labels
for index, row in df_sea_sorted_by_total.iterrows():
    plt.text(row['CarsInMillions'], df_sea_sorted_by_total.index.get_loc(index), f' {row["CarsByCountryTotal"]:,}', va='center')

plt.savefig('sea_total_cars.png')

print("Đã tạo 2 biểu đồ so sánh các nước Đông Nam Á.")
print("\nThông tin chi tiết của các nước có trong dữ liệu:")
print(df_sea[['country', 'CarsBy1000People', 'CarsByCountryTotal']].to_string(index=False))