import pandas as pd

# Load the dataset
df = pd.read_csv('cars-by-country-2025.csv')

# Find the data for Vietnam
vietnam_data = df[df['country'] == 'Vietnam']

# Check if data for Vietnam was found and print it
if not vietnam_data.empty:
    print("Dưới đây là thông tin về Việt Nam có trong bộ dữ liệu:")
    print(vietnam_data.to_string(index=False))
else:
    print("Không tìm thấy thông tin cho Việt Nam trong bộ dữ liệu.")