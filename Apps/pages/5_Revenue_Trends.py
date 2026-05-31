import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os

st.set_page_config(
    page_title="Revenue Trends | Olist Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CSS styling (matching main landing page) ─────────────────────────────────
st.markdown("""
<style>
#MainMenu {visibility:hidden;}
footer     {visibility:hidden;}
header     {visibility:hidden;}

.stApp {
    background: radial-gradient(ellipse at 10% 40%, rgba(108,99,255,.12) 0%, transparent 50%),
                radial-gradient(ellipse at 90% 15%, rgba(72,202,228,.1) 0%, transparent 48%),
                linear-gradient(160deg, #060612 0%, #0a0118 55%, #000d20 100%) !important;
}

.block-container {
    padding: 50px 40px 80px 40px !important;
    max-width: 100% !important;
}

/* Badge */
.badge {
    display:inline-block;
    background:rgba(108,99,255,.15);
    border:1px solid rgba(108,99,255,.45);
    color:#a78bfa;
    padding:.35rem 1.2rem;
    border-radius:50px;
    font-size:.75rem;
    letter-spacing:.12em;
    font-weight:600;
    text-transform:uppercase;
    margin-bottom:20px;
}

/* Header gradient title */
.page-title {
    font-size: 2.8rem;
    font-weight:900;
    line-height:1.15;
    background: linear-gradient(135deg,#fff 0%,#c4b5fd 50%,#48cae4 100%);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    background-clip:text;
    margin:0 0 10px 0;
    letter-spacing:-.02em;
}

/* Subtitle */
.page-sub {
    font-size:1.05rem;
    color:#94a3b8;
    margin-bottom:36px;
}

/* Custom premium metrics grid */
.metric-grid {
    display: flex;
    gap: 16px;
    margin-bottom: 36px;
    flex-wrap: wrap;
}
.metric-box {
    flex: 1;
    min-width: 240px;
    background: rgba(255,255,255,.03);
    border: 1px solid rgba(255,255,255,.07);
    padding: 24px 28px;
    border-radius: 20px;
    transition: all 0.3s ease;
}
.metric-box:hover {
    border-color: rgba(108,99,255,.4);
    transform: translateY(-3px);
    box-shadow: 0 12px 30px rgba(108,99,255,.12);
}
.metric-lbl {
    font-size: .75rem;
    color: #64748b;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 6px;
}
.metric-val {
    font-size: 2.3rem;
    font-weight: 800;
    background: linear-gradient(135deg,#a78bfa,#48cae4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* Section titles for subheaders */
.section-title {
    font-size: 1.4rem;
    color: #f1f5f9;
    font-weight: 700;
    margin-top: 40px;
    margin-bottom: 18px;
}
</style>
""", unsafe_allow_html=True)

# Back to Home navigation
st.page_link("app.py", label="← Back to Main Dashboard", icon="🏠")

# Header Section
st.markdown('<div class="badge">📈 Growth Trends</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">Monthly Revenue &amp; Growth Trend</h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">Tracking Olist\'s expansion, monthly transactional values, and overall marketplace volume growth.</p>', unsafe_allow_html=True)

# Connect to DB
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "ecommerce.db")
conn = sqlite3.connect(DB_PATH)

# Bonus KPI 1 Query
query = """
SELECT 
    substr(order_purchase_timestamp, 1, 7) AS month,
    COUNT(orders.order_id) AS total_orders,
    ROUND(SUM(payment_value), 2) AS monthly_revenue
FROM orders
JOIN payments ON orders.order_id = payments.order_id
WHERE order_status = 'delivered'
GROUP BY month
ORDER BY month
"""
df = pd.read_sql(query, conn)

# Remove nulls
df = df[df['month'].notna()]

all_time_rev = df['monthly_revenue'].sum()
all_time_orders = df['total_orders'].sum()

# Display beautiful custom metric cards
st.markdown('<div class="section-title">📊 All-Time Performance</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="metric-grid">
  <div class="metric-box">
    <div class="metric-lbl">Total Delivered Revenue (All Time)</div>
    <div class="metric-val">R$ {all_time_rev:,.2f}</div>
  </div>
  <div class="metric-box">
    <div class="metric-lbl">Total Delivered Orders</div>
    <div class="metric-val">{all_time_orders:,}</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">📈 Monthly Trend Visualizations</div>', unsafe_allow_html=True)

# Revenue line chart
fig1 = px.line(
    df, 
    x="month", 
    y="monthly_revenue",
    title="Monthly Revenue Trend (R$)",
    markers=True,
    labels={"month": "Month", "monthly_revenue": "Revenue (R$)"},
    color_discrete_sequence=["#48CAE4"] # teal
)
fig1.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Month"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Revenue (R$)")
)
fig1.update_xaxes(tickangle=45)
st.plotly_chart(fig1, use_container_width=True)

# Orders bar chart
fig2 = px.bar(
    df, 
    x="month", 
    y="total_orders",
    title="Monthly Order Volume",
    labels={"month": "Month", "total_orders": "Total Orders"},
    color_discrete_sequence=["#6C63FF"] # purple
)
fig2.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Month"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Total Orders")
)
fig2.update_xaxes(tickangle=45)
st.plotly_chart(fig2, use_container_width=True)

conn.close()
