import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time

# -----------------------------
# CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="MMTC Professional Trading Dashboard",
    page_icon="💹",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# STYLES
# -----------------------------
st.markdown(
    """
    <style>
    .main { background-color: #0E1117; color: #FAFAFA; }
    .stMetricValue { font-size: 28px !important; }
    .stMetricLabel { font-size: 15px !important; }
    .win { color: #33FF99; }
    .loss { color: #FF4C4C; }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.header("⚙️ Control Panel")
symbols = ["GOLD", "XAUUSD", "EURUSD", "USDJPY", "NAS100", "SPX500"]
selected_symbol = st.sidebar.selectbox("Select Symbol", symbols)

show_live = st.sidebar.checkbox("🔄 Show Real-time Updates", value=True)
refresh_rate = st.sidebar.slider("Refresh interval (seconds)", 5, 60, 10)

# -----------------------------
# MOCK DATA SIMULATION
# -----------------------------
def generate_data():
    np.random.seed(int(time.time()) % 10000)
    data = pd.DataFrame({
        'Time': pd.date_range(end=pd.Timestamp.now(), periods=30, freq='H'),
        'Profit': np.random.normal(0, 50, 30).cumsum()
    })
    return data

# -----------------------------
# PAGE 1: SIGNAL & REAL-TIME STATUS
# -----------------------------

def page_signal():
    st.title(f"📊 MMTC Smart Dashboard — {selected_symbol}")

    # Mock trade signal data
    probability = np.random.randint(65, 95)
    tp = round(np.random.uniform(3360, 3380), 2)
    sl = tp - round(np.random.uniform(5, 10), 2)
    entry = sl + (tp - sl) / 2

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="🎯 Trade Decision", value="SELL" if probability > 70 else "BUY")
    with col2:
        st.metric(label="📈 Probability", value=f"{probability}%", delta_color="normal")
    with col3:
        color = "#FF4C4C" if probability > 70 else "#33FF99"
        st.markdown(f"<h4 style='color:{color}'>Entry: {entry} | TP: {tp} | SL: {sl}</h4>", unsafe_allow_html=True)

    st.subheader("📉 Real-time P/L (Profit / Loss)")
    df = generate_data()
    fig = px.line(df, x='Time', y='Profit', title='Live Profit/Loss Performance',
                  color_discrete_sequence=['#00FFFF'] if df['Profit'].iloc[-1] > 0 else ['#FF4C4C'])
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.subheader("📋 Explanation")
    st.write(
        f"""
        **สรุปการตัดสินใจ:** ระบบ MMTC วิเคราะห์แนวโน้มของ {selected_symbol} ในกรอบเวลา 15 นาที → 4 ชั่วโมง
        โดยใช้ EMA, MACD, RSI, และความผันผวน ATR เพื่อให้คะแนนความมั่นใจ.

        **สัญญาณล่าสุด:** {'SELL 🔴' if probability > 70 else 'BUY 🟢'}

        **ความมั่นใจ:** {probability}% — โอกาสชนะสูงในแนวโน้มปัจจุบัน.
        """
    )

# -----------------------------
# PAGE 2: PERFORMANCE SUMMARY
# -----------------------------

def page_performance():
    st.title("📅 Performance Summary")

    # Mock statistics
    data = {
        'Date': pd.date_range(end=pd.Timestamp.now(), periods=15),
        'WinRate': np.random.uniform(60, 95, 15),
        'Profit': np.random.normal(0, 100, 15).cumsum()
    }
    df = pd.DataFrame(data)

    # Summary KPIs
    total_trades = 125
    win_rate = df['WinRate'].mean()
    total_profit = df['Profit'].iloc[-1]

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Trades", f"{total_trades}")
    c2.metric("Win Rate", f"{win_rate:.2f}%")
    c3.metric("Net Profit", f"${total_profit:.2f}", delta=f"{(total_profit/total_trades):.2f} avg/trade")

    st.markdown("---")

    # WinRate line chart
    fig1 = px.line(df, x='Date', y='WinRate', title='Win Rate Over Time', color_discrete_sequence=['#33FF99'])
    st.plotly_chart(fig1, use_container_width=True)

    # Profit chart
    fig2 = px.bar(df, x='Date', y='Profit', title='Cumulative Profit by Date', color='Profit',
                  color_continuous_scale=['#FF4C4C', '#00FFFF'])
    st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# MAIN NAVIGATION
# -----------------------------

page = st.sidebar.radio("📑 Select Dashboard Page", ["1️⃣ Signal & Real-time", "2️⃣ Performance Summary"])
if page.startswith("1"):
    page_signal()
else:
    page_performance()

# -----------------------------
# LIVE REFRESH (optional)
# -----------------------------
if show_live:
    st.experimental_rerun()
