import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------
# Custom Font
# ------------------------
font_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;600;700&display=swap');
html, body, [class*="css"] {
    font-family: 'Vazirmatn', sans-serif;
}
</style>
"""
st.markdown(font_css, unsafe_allow_html=True)

# ------------------------
# Load Data
# ------------------------
EXCEL_PATH = "Pharmacy_List.xlsx"

df = pd.read_excel(EXCEL_PATH)

df = df[['کد مشترک', 'نام مشترک', 'گروه مشتری', 'آدرس کلی', 'آدرس', 'تلفن']]
df.columns = ['id', 'name', 'category', 'district', 'address', 'phone']

# ------------------------
# Sidebar
# ------------------------
st.sidebar.image("logo.svg", width=160)
page = st.sidebar.radio(
    "صفحه را انتخاب کن",
    ["Dashboard", "Customers", "Reports"]
)
st.sidebar.info("Medsales Dashboard – نسخه 1.0")

# ------------------------
# Dashboard
# ------------------------
if page == "Dashboard":
    st.title("📊 Medsales Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("تعداد کل مشتریان", len(df))
    with col2:
        st.metric("تعداد داروخانه‌ها", len(df[df['category'] == "داروخانه"]))
    with col3:
        st.metric("کالا پزشکی", len(df[df['category'] == "کالا پزشکی"]))

    st.subheader("مشتریان براساس منطقه")

    region_count = df['district'].value_counts().reset_index()
    region_count.columns = ['district', 'count']

    fig = px.bar(region_count, x='district', y='count', color='district')
    st.plotly_chart(fig, use_container_width=True)

# ------------------------
# Customers
# ------------------------
elif page == "Customers":
    st.title("📋 لیست مشتریان")

    search = st.text_input("جستجو")

    filtered = df[df["name"].str.contains(search, case=False, na=False)]
    st.dataframe(filtered, use_container_width=True)

# ------------------------
# Reports
# ------------------------
elif page == "Reports":
    st.title("📈 گزارش‌ها")

    st.subheader("تحلیل نوع مشتری")

    cat_count = df['category'].value_counts().reset_index()
    cat_count.columns = ['category', 'count']

    fig = px.pie(cat_count, names='category', values='count')
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("تحلیل منطقه‌ای")
    fig2 = px.histogram(df, x='district', color='district')
    st.plotly_chart(fig2, use_container_width=True)
