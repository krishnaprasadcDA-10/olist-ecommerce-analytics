import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os

st.set_page_config(
    page_title="Review & Payment | Olist Analytics",
    page_icon="⭐",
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
</style>
""", unsafe_allow_html=True)

# Back to Home navigation
st.page_link("app.py", label="← Back to Main Dashboard", icon="🏠")

# Header Section
st.markdown('<div class="badge">⭐ Quality &amp; Payment</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">Review &amp; Payment Analysis</h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">Exploring the intersection of customer reviews (specifically top 5-star ratings) and payment structures.</p>', unsafe_allow_html=True)

# Connect to DB
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "ecommerce.db")
conn = sqlite3.connect(DB_PATH)

# KPI 2 Query
query = """
SELECT 
    COUNT(orders.order_id) AS total_orders,
    ROUND(AVG(payment_value), 2) AS avg_payment_value
FROM orders
JOIN reviews ON orders.order_id = reviews.order_id
JOIN payments ON orders.order_id = payments.order_id
WHERE reviews.review_score = 5
AND payments.payment_type = 'credit_card'
"""
df = pd.read_sql(query, conn)

total_5star_cc = df['total_orders'].values[0]
avg_pay_value = df['avg_payment_value'].values[0]

# Display beautiful custom metric cards
st.markdown(f"""
<div class="metric-grid">
  <div class="metric-box">
    <div class="metric-lbl">5-Star &amp; Credit Card Orders</div>
    <div class="metric-val">{total_5star_cc:,}</div>
  </div>
  <div class="metric-box">
    <div class="metric-lbl">Avg Payment Value</div>
    <div class="metric-val">R$ {avg_pay_value:,.2f}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Review score distribution chart
query2 = """
SELECT reviews.review_score, COUNT(orders.order_id) AS total_orders
FROM orders
JOIN reviews ON orders.order_id = reviews.order_id
GROUP BY reviews.review_score
ORDER BY reviews.review_score
"""
df2 = pd.read_sql(query2, conn)

fig = px.bar(
    df2, 
    x="review_score", 
    y="total_orders",
    title="Order Count by Review Score",
    color="review_score",
    color_continuous_scale=["#6C63FF", "#48CAE4"],
    labels={"review_score": "Review Score", "total_orders": "Total Orders"}
)
fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    coloraxis_showscale=False,
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Review Score (1-5)", dtick=1),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Total Orders")
)
st.plotly_chart(fig, use_container_width=True)

conn.close()
