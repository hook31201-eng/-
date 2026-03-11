import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime, timedelta

# 設定網頁標題
st.set_page_config(page_title="台積電股價查詢器", layout="centered")

st.title("📊 台積電 (2330) 股價長條圖查詢")
st.write("請在左側側邊欄選擇日期區間，系統將自動抓取資料並繪圖。")

# --- 側邊欄設定 ---
st.sidebar.header("查詢條件")
# 預設顯示過去一個月的資料
default_start = datetime.now() - timedelta(days=30)
default_end = datetime.now()

start_date = st.sidebar.date_input("起始日期", default_start)
end_date = st.sidebar.date_input("結束日期", default_end)

# --- 資料抓取與顯示 ---
if start_date > end_date:
    st.error("錯誤：起始日期不能大於結束日期！")
else:
    with st.spinner('資料抓取中...'):
        # 抓取台積電資料
        df = yf.download('2330.TW', start=start_date, end=end_date)

    if not df.empty:
        # 繪圖
        fig, ax = plt.subplots(figsize=(10, 5))
        
        # 處理資料格式 (Streamlit 繪圖建議)
        close_prices = df['Close'].squeeze()
        ax.bar(df.index, close_prices, color='#4682B4')
        
        ax.set_title(f"TSMC (2330) Close Price", fontsize=14)
        ax.set_xlabel("Date")
        ax.set_ylabel("Price (TWD)")
        plt.xticks(rotation=45)
        
        # 在 Streamlit 顯示圖表
        st.pyplot(fig)
        
        # 顯示原始數據表格 (可選)
        if st.checkbox("顯示原始數據表格"):
            st.dataframe(df)
    else:
        st.warning("此區間內無交易資料，請嘗試調整日期。")

st.info("註：若部署於雲端伺服器，中文字型可能無法正常顯示，圖表標題建議使用英文。")
