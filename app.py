import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Cấu hình trang ---
st.set_page_config(
    page_title="Phân Tích Dữ Liệu Ô Tô Toàn Cầu",
    page_icon="🚗",
    layout="wide"
)

# --- Hàm để tải dữ liệu (có cache để tối ưu hiệu suất) ---
@st.cache_data
def load_data(filepath):
    """Tải dữ liệu từ tệp CSV."""
    df = pd.read_csv(filepath)
    return df

# --- Tải dữ liệu ---
try:
    df = load_data('cars-by-country-2025.csv')
except FileNotFoundError:
    st.error("Lỗi: Không tìm thấy tệp 'cars-by-country-2025.csv'. Vui lòng đảm bảo tệp này nằm cùng thư mục với tệp app.py.")
    st.stop()


# --- Tiêu đề chính của ứng dụng ---
st.title("🚗 Bảng điều khiển Phân Tích Dữ Liệu Ô Tô Toàn Cầu")
st.write("Ứng dụng này giúp khám phá dữ liệu về số lượng ô tô ở các quốc gia trên thế giới.")

# --- Hiển thị dữ liệu thô ---
if st.checkbox("Hiển thị dữ liệu thô"):
    st.subheader("Dữ liệu gốc")
    st.dataframe(df)

# --- Phân tích và Trực quan hóa ---
st.header("Khám phá và Trực quan hóa Dữ liệu")

# --- Bố cục 2 cột ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Bảng xếp hạng các quốc gia")

    # Chọn tiêu chí xếp hạng
    sort_option = st.selectbox(
        "Chọn tiêu chí xếp hạng:",
        ('Tổng lượng ô tô', 'Lượng ô tô trên 1000 dân')
    )

    # Slider để chọn số lượng quốc gia hiển thị
    num_countries = st.slider("Chọn số lượng quốc gia hàng đầu (Top N):", 5, 50, 10)

    if sort_option == 'Tổng lượng ô tô':
        # Sắp xếp theo tổng lượng ô tô
        top_n_df = df.sort_values(by='CarsByCountryTotal', ascending=False).head(num_countries)
        top_n_df['DisplayValue'] = top_n_df['CarsByCountryTotal'] / 1_000_000 # Chuyển sang triệu

        fig, ax = plt.subplots(figsize=(10, 8))
        sns.barplot(y='country', x='DisplayValue', data=top_n_df, ax=ax, palette='plasma')
        ax.set_title(f'Top {num_countries} Quốc Gia có Tổng Lượng Ô tô Lớn Nhất')
        ax.set_xlabel('Tổng Lượng Ô tô (triệu)')
        ax.set_ylabel('Quốc gia')
        st.pyplot(fig)

    else:
        # Sắp xếp theo lượng ô tô trên 1000 dân
        top_n_df = df.sort_values(by='CarsBy1000People', ascending=False).head(num_countries)

        fig, ax = plt.subplots(figsize=(10, 8))
        sns.barplot(y='country', x='CarsBy1000People', data=top_n_df, ax=ax, palette='viridis')
        ax.set_title(f'Top {num_countries} Quốc Gia có Lượng Ô tô trên 1000 Dân Cao Nhất')
        ax.set_xlabel('Số lượng ô tô trên 1000 dân')
        ax.set_ylabel('Quốc gia')
        st.pyplot(fig)


with col2:
    st.subheader("Tra cứu thông tin theo Quốc gia")

    # Tạo danh sách quốc gia để chọn
    country_list = sorted(df['country'].unique())
    selected_country = st.selectbox("Chọn một quốc gia:", country_list)

    if selected_country:
        # Lọc dữ liệu cho quốc gia đã chọn
        country_data = df[df['country'] == selected_country].iloc[0]

        st.markdown(f"### Dữ liệu cho: **{selected_country}**")

        # Hiển thị dữ liệu bằng các metric của Streamlit
        st.metric(label="Tổng Lượng Ô tô", value=f"{country_data['CarsByCountryTotal']:,}")
        st.metric(label="Lượng Ô tô trên 1000 Dân", value=f"{country_data['CarsBy1000People']:,}")
        st.metric(label="Năm dữ liệu", value=country_data['CarsByCountryDataYear'])

        st.markdown("---")
        # Hiển thị bảng tóm tắt thống kê toàn cầu để so sánh
        st.write("Bảng tóm tắt thống kê toàn cầu để tham khảo:")
        st.dataframe(df.describe())


# --- Chân trang ---
st.markdown("---")
st.write("Ứng dụng được tạo bằng Streamlit bởi Hoang.")