import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os

st.set_page_config(
    page_title="Delivery Analysis | Olist Analytics",
    page_icon="📦",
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
st.markdown('<div class="badge">📦 Logistics Analysis</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">Delivery Speed &amp; Customer Satisfaction</h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">Analyzing how logistics transit times impact review scores and customer retention.</p>', unsafe_allow_html=True)

# Connect to DB
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "ecommerce.db")
conn = sqlite3.connect(DB_PATH)

# KPI 3 - Pet shop delivery days
query1 = """
SELECT 
    ROUND(AVG(
        julianday(order_delivered_customer_date) - 
        julianday(order_purchase_timestamp)
    ), 2) AS avg_delivery_days
FROM orders
JOIN order_items ON orders.order_id = order_items.order_id
JOIN products ON order_items.product_id = products.product_id
WHERE products.product_category_name = 'pet_shop'
AND order_delivered_customer_date IS NOT NULL
"""
df1 = pd.read_sql(query1, conn)
avg_pet_days = df1['avg_delivery_days'].values[0]

# Display Pet Shop Metric Card
st.markdown('<div class="section-title">🐾 Pet Shop Delivery speed</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="metric-grid" style="max-width: 320px;">
  <div class="metric-box">
    <div class="metric-lbl">Avg Delivery Days (Pet Shop)</div>
    <div class="metric-val">{avg_pet_days} Days</div>
  </div>
</div>
""", unsafe_allow_html=True)

# KPI 5 - Shipping days vs review score
query2 = """
SELECT 
    reviews.review_score,
    ROUND(AVG(
        julianday(order_delivered_customer_date) - 
        julianday(order_purchase_timestamp)
    ), 2) AS avg_delivery_days,
    COUNT(orders.order_id) AS total_orders
FROM orders
JOIN reviews ON orders.order_id = reviews.order_id
WHERE order_delivered_customer_date IS NOT NULL
GROUP BY reviews.review_score
ORDER BY reviews.review_score DESC
"""
df2 = pd.read_sql(query2, conn)

st.markdown('<div class="section-title">⭐ Delivery Speed vs Review Score</div>', unsafe_allow_html=True)
st.markdown("<p style='color:#94a3b8; font-size:.9rem; margin-top:-10px; margin-bottom: 24px;'>Determining whether faster delivery times directly correlate with higher review scores.</p>", unsafe_allow_html=True)

# Plotly chart
fig = px.bar(
    df2, 
    x="review_score", 
    y="avg_delivery_days",
    title="Average Delivery Days by Review Score",
    color="avg_delivery_days",
    color_continuous_scale=["#48CAE4", "#6C63FF"], # teal to purple gradient
    labels={"review_score": "Review Score (1-5)", "avg_delivery_days": "Avg Delivery Days"}
)
fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    coloraxis_showscale=False,
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Review Score (1-5)", dtick=1),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Avg Delivery Days")
)
st.plotly_chart(fig, use_container_width=True)

st.markdown('<div class="section-title">📋 Summary Table</div>', unsafe_allow_html=True)
# Beautifully formatted DataFrame
formatted_df2 = df2.copy()
formatted_df2.columns = ["Review Score", "Avg Delivery Days", "Total Orders"]
st.dataframe(formatted_df2, use_container_width=True)

conn.close()
