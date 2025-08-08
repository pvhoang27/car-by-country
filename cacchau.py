import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Tải bộ dữ liệu chính từ tệp CSV của bạn
df_cars = pd.read_csv('cars-by-country-2025.csv')

# Định nghĩa sẵn bản đồ các nước theo châu lục để tránh lỗi mạng và lỗi 'url' not defined
continent_map = {
    'Asia': ['Afghanistan', 'Armenia', 'Azerbaijan', 'Bahrain', 'Bangladesh', 'Bhutan', 'Brunei', 'Cambodia', 'China', 'Cyprus', 'Georgia', 'India', 'Indonesia', 'Iran', 'Iraq', 'Israel', 'Japan', 'Jordan', 'Kazakhstan', 'Kuwait', 'Kyrgyzstan', 'Laos', 'Lebanon', 'Malaysia', 'Maldives', 'Mongolia', 'Myanmar', 'Nepal', 'North Korea', 'Oman', 'Pakistan', 'Palestine', 'Philippines', 'Qatar', 'Saudi Arabia', 'Singapore', 'South Korea', 'Sri Lanka', 'Syria', 'Taiwan', 'Tajikistan', 'Thailand', 'Timor-Leste', 'Turkey', 'Turkmenistan', 'United Arab Emirates', 'Uzbekistan', 'Vietnam', 'Yemen'],
    'Europe': ['Albania', 'Andorra', 'Austria', 'Belarus', 'Belgium', 'Bosnia and Herzegovina', 'Bulgaria', 'Croatia', 'Czech Republic', 'Denmark', 'Estonia', 'Finland', 'France', 'Germany', 'Greece', 'Hungary', 'Iceland', 'Ireland', 'Isle of Man', 'Italy', 'Jersey', 'Latvia', 'Liechtenstein', 'Lithuania', 'Luxembourg', 'Malta', 'Moldova', 'Monaco', 'Montenegro', 'Netherlands', 'North Macedonia', 'Norway', 'Poland', 'Portugal', 'Romania', 'Russia', 'San Marino', 'Serbia', 'Slovakia', 'Slovenia', 'Spain', 'Sweden', 'Switzerland', 'Ukraine', 'United Kingdom', 'Guernsey', 'Gibraltar'],
    'Africa': ['Algeria', 'Angola', 'Benin', 'Botswana', 'Burkina Faso', 'Burundi', 'Cape Verde', 'Cameroon', 'Central African Republic', 'Chad', 'Comoros', 'Congo', 'Djibouti', 'Egypt', 'Equatorial Guinea', 'Eritrea', 'Eswatini', 'Ethiopia', 'Gabon', 'Gambia', 'Ghana', 'Guinea', 'Guinea-Bissau', 'Ivory Coast', 'Kenya', 'Lesotho', 'Liberia', 'Libya', 'Madagascar', 'Malawi', 'Mali', 'Mauritania', 'Mauritius', 'Morocco', 'Mozambique', 'Namibia', 'Niger', 'Nigeria', 'Rwanda', 'Sao Tome and Principe', 'Senegal', 'Seychelles', 'Sierra Leone', 'Somalia', 'South Africa', 'South Sudan', 'Sudan', 'Tanzania', 'Togo', 'Tunisia', 'Uganda', 'Zambia', 'Zimbabwe'],
    'North America': ['Antigua and Barbuda', 'Bahamas', 'Barbados', 'Belize', 'Canada', 'Costa Rica', 'Cuba', 'Dominica', 'Dominican Republic', 'El Salvador', 'Grenada', 'Guatemala', 'Haiti', 'Honduras', 'Jamaica', 'Mexico', 'Nicaragua', 'Panama', 'Saint Kitts and Nevis', 'Saint Lucia', 'Saint Vincent and the Grenadines', 'Trinidad and Tobago', 'United States'],
    'South America': ['Argentina', 'Bolivia', 'Brazil', 'Chile', 'Colombia', 'Ecuador', 'Guyana', 'Paraguay', 'Peru', 'Suriname', 'Uruguay', 'Venezuela'],
    'Oceania': ['Australia', 'Fiji', 'Kiribati', 'Marshall Islands', 'Micronesia', 'Nauru', 'New Zealand', 'Palau', 'Papua New Guinea', 'Samoa', 'Solomon Islands', 'Tonga', 'Tuvalu', 'Vanuatu']
}

# Tạo cột 'Continent' bằng cách ánh xạ từ quốc gia
country_to_continent = {country: continent for continent, countries in continent_map.items() for country in countries}
df_cars['Continent'] = df_cars['country'].map(country_to_continent)

# Ước tính dân số để tính trung bình có trọng số
df_cars['Population'] = np.where(df_cars['CarsBy1000People'] > 0,
                                   (df_cars['CarsByCountryTotal'] / df_cars['CarsBy1000People']) * 1000,
                                   0)

# Nhóm theo châu lục và tổng hợp dữ liệu
continent_data = df_cars.groupby('Continent').agg(
    Total_Cars=('CarsByCountryTotal', 'sum'),
    Total_Population=('Population', 'sum')
).reset_index()

# Tính tỷ lệ xe trên 1000 dân (trung bình có trọng số)
continent_data['Cars_Per_1000_People'] = np.where(continent_data['Total_Population'] > 0,
                                                 (continent_data['Total_Cars'] / continent_data['Total_Population']) * 1000,
                                                 0).round(0)

# In ra kết quả để kiểm tra
print("Dữ liệu tổng hợp theo châu lục:")
print(continent_data)

# (Phần code vẽ biểu đồ có thể thêm vào đây nếu muốn)
# Vẽ biểu đồ tổng số xe
plt.figure(figsize=(12, 7))
continent_data_sorted_total = continent_data.sort_values('Total_Cars', ascending=False)
ax1 = sns.barplot(x='Total_Cars', y='Continent', data=continent_data_sorted_total, palette='cubehelix')
plt.title('Tổng Lượng Ô tô theo Châu lục', fontsize=16)
plt.xlabel('Tổng lượng ô tô (trăm triệu)', fontsize=12)
plt.ylabel('Châu lục', fontsize=12)
ax1.xaxis.set_major_formatter(lambda x, pos: f'{x/100_000_000:.1f}')
plt.tight_layout()
plt.savefig('continent_total_cars.png')

# Vẽ biểu đồ xe trên 1000 dân
plt.figure(figsize=(12, 7))
continent_data_sorted_per_capita = continent_data.sort_values('Cars_Per_1000_People', ascending=False)
ax2 = sns.barplot(x='Cars_Per_1000_People', y='Continent', data=continent_data_sorted_per_capita, palette='rocket')
plt.title('Lượng Ô tô trên 1000 Dân theo Châu lục', fontsize=16)
plt.xlabel('Số lượng ô tô trên 1000 dân (trung bình có trọng số)', fontsize=12)
plt.ylabel('Châu lục', fontsize=12)
for p in ax2.patches:
    width = p.get_width()
    plt.text(width + 5, p.get_y() + p.get_height()/2. + 0.1, f'{int(width)}', ha = 'left', va = 'center')
plt.tight_layout()
plt.savefig('continent_cars_per_1000_people.png')