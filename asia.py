import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('cars-by-country-2025.csv')

# List of Asian countries based on search results
asian_countries = [
    'India', 'China', 'Indonesia', 'Pakistan', 'Bangladesh', 'Japan',
    'Philippines', 'Vietnam', 'Iran', 'Turkey', 'Thailand', 'Myanmar',
    'South Korea', 'Iraq', 'Afghanistan', 'Yemen', 'Uzbekistan', 'Malaysia',
    'Saudi Arabia', 'Nepal', 'North Korea', 'Syria', 'Sri Lanka',
    'Kazakhstan', 'Cambodia', 'Jordan', 'United Arab Emirates', 'Tajikistan',
    'Azerbaijan', 'Israel', 'Laos', 'Turkmenistan', 'Kyrgyzstan', 'Singapore',
    'Lebanon', 'Oman', 'Kuwait', 'Georgia', 'Mongolia', 'Qatar',
    'Armenia', 'Bahrain', 'Timor-Leste', 'Cyprus', 'Bhutan', 'Maldives', 'Brunei',
    # Adding Palestine based on previous data explorations, though it may not be in all lists
    'Palestine'
]

# Filter for Asian countries present in the dataset
df_asia = df[df['country'].isin(asian_countries)].copy()

# --- Analysis 1: Cars By 1000 People ---

# Sort Asian countries by CarsBy1000People
df_asia_sorted_per_capita = df_asia.sort_values('CarsBy1000People', ascending=False).reset_index(drop=True)

# Find Vietnam's rank
try:
    vietnam_rank_per_capita = df_asia_sorted_per_capita[df_asia_sorted_per_capita['country'] == 'Vietnam'].index[0] + 1
    vietnam_per_capita_value = df_asia_sorted_per_capita.loc[df_asia_sorted_per_capita['country'] == 'Vietnam', 'CarsBy1000People'].values[0]
except IndexError:
    vietnam_rank_per_capita = "N/A"
    vietnam_per_capita_value = "N/A"


# Plot the Top 15 countries for context
top_15_asia_per_capita = df_asia_sorted_per_capita.head(15)

# Add Vietnam to the plot if it's not in the top 15
if vietnam_rank_per_capita != "N/A" and vietnam_rank_per_capita > 15:
    vietnam_data = df_asia[df_asia['country'] == 'Vietnam']
    top_15_asia_per_capita = pd.concat([top_15_asia_per_capita, vietnam_data], ignore_index=True)


plt.figure(figsize=(12, 8))
barplot_per_capita = sns.barplot(x='CarsBy1000People', y='country', data=top_15_asia_per_capita, palette='crest')
plt.title('So sánh Lượng Ô tô trên 1000 Dân tại Châu Á (Top 15 và Việt Nam)', fontsize=16)
plt.xlabel('Số lượng ô tô trên 1000 dân', fontsize=12)
plt.ylabel('Quốc gia', fontsize=12)

# Highlight Vietnam's bar
for bar in barplot_per_capita.patches:
    if bar.get_y() + bar.get_height() / 2 == top_15_asia_per_capita[top_15_asia_per_capita['country'] == 'Vietnam'].index[0] + 0.5:
         bar.set_color('red')

plt.tight_layout()
plt.savefig('asia_cars_per_1000_people.png')


# --- Analysis 2: Total Cars By Country ---

# Sort Asian countries by CarsByCountryTotal
df_asia_sorted_total = df_asia.sort_values('CarsByCountryTotal', ascending=False).reset_index(drop=True)
df_asia_sorted_total['CarsInMillions'] = df_asia_sorted_total['CarsByCountryTotal'] / 1_000_000

# Find Vietnam's rank
try:
    vietnam_rank_total = df_asia_sorted_total[df_asia_sorted_total['country'] == 'Vietnam'].index[0] + 1
    vietnam_total_value = df_asia_sorted_total.loc[df_asia_sorted_total['country'] == 'Vietnam', 'CarsInMillions'].values[0]
except IndexError:
    vietnam_rank_total = "N/A"
    vietnam_total_value = "N/A"

# Plot the Top 15 countries
top_15_asia_total = df_asia_sorted_total.head(15)

# Add Vietnam if not in top 15
if vietnam_rank_total != "N/A" and vietnam_rank_total > 15:
    vietnam_data_total = df_asia_sorted_total[df_asia_sorted_total['country'] == 'Vietnam']
    top_15_asia_total = pd.concat([top_15_asia_total, vietnam_data_total], ignore_index=True)


plt.figure(figsize=(12, 8))
barplot_total = sns.barplot(x='CarsInMillions', y='country', data=top_15_asia_total, palette='magma')
plt.title('So sánh Tổng Lượng Ô tô tại Châu Á (Top 15 và Việt Nam)', fontsize=16)
plt.xlabel('Tổng lượng ô tô (triệu)', fontsize=12)
plt.ylabel('Quốc gia', fontsize=12)

# Highlight Vietnam's bar
for bar in barplot_total.patches:
    # This logic is a bit tricky if Vietnam is added at the end. A better way is to check the label.
    if barplot_total.get_yticklabels()[int(bar.get_y())].get_text() == 'Vietnam':
        bar.set_color('blue')


plt.tight_layout()
plt.savefig('asia_total_cars.png')


print(f"Bảng xếp hạng của Việt Nam ở Châu Á (trong số {len(df_asia)} quốc gia có dữ liệu):")
print(f"- Tỷ lệ xe/1000 dân: Hạng {vietnam_rank_per_capita} với {vietnam_per_capita_value} xe.")
print(f"- Tổng số xe: Hạng {vietnam_rank_total} với {vietnam_total_value:.2f} triệu xe.")