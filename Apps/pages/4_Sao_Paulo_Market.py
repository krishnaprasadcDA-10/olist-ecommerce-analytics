import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os

st.set_page_config(
    page_title="São Paulo Market | Olist Analytics",
    page_icon="🏙️",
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
st.markdown('<div class="badge">🏙️ Regional Market</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">São Paulo Customer Analysis</h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">Deep dive into Olist\'s biggest local market, focusing on purchasing power and comparative order volumes.</p>', unsafe_allow_html=True)

# Connect to DB
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "ecommerce.db")
conn = sqlite3.connect(DB_PATH)

# KPI 4 Query
query1 = """
SELECT 
    ROUND(AVG(order_items.price), 2) AS avg_price,
    ROUND(AVG(payments.payment_value), 2) AS avg_payment_value
FROM orders
JOIN customers ON orders.customer_id = customers.customer_id
JOIN order_items ON orders.order_id = order_items.order_id
JOIN payments ON orders.order_id = payments.order_id
WHERE customers.customer_city = 'sao paulo'
"""
df1 = pd.read_sql(query1, conn)
avg_sp_price = df1['avg_price'].values[0]
avg_sp_pay = df1['avg_payment_value'].values[0]

# Display beautiful custom metric cards
st.markdown('<div class="section-title">📊 São Paulo Averages</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="metric-grid">
  <div class="metric-box">
    <div class="metric-lbl">Avg Product Price (São Paulo)</div>
    <div class="metric-val">R$ {avg_sp_price:,.2f}</div>
  </div>
  <div class="metric-box">
    <div class="metric-lbl">Avg Payment Value (São Paulo)</div>
    <div class="metric-val">R$ {avg_sp_pay:,.2f}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Top 10 cities by orders for comparison
query2 = """
SELECT 
    customers.customer_city AS city,
    COUNT(orders.order_id) AS total_orders,
    ROUND(AVG(payments.payment_value), 2) AS avg_payment
FROM orders
JOIN customers ON orders.customer_id = customers.customer_id
JOIN payments ON orders.order_id = payments.order_id
GROUP BY city
ORDER BY total_orders DESC
LIMIT 10
"""
df2 = pd.read_sql(query2, conn)

st.markdown('<div class="section-title">🏙️ Top 10 Cities Comparison</div>', unsafe_allow_html=True)
st.markdown("<p style='color:#94a3b8; font-size:.9rem; margin-top:-10px; margin-bottom: 24px;'>Comparing São Paulo's sheer order volume and checkout size against other leading Brazilian cities.</p>", unsafe_allow_html=True)

fig = px.bar(
    df2, 
    x="city", 
    y="total_orders",
    title="Top 10 Cities - Total Orders",
    color="avg_payment",
    color_continuous_scale=["#6C63FF", "#48CAE4"], # purple to teal gradient
    labels={"city": "City", "total_orders": "Total Orders", "avg_payment": "Avg Payment (R$)"}
)
fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    coloraxis_colorbar=dict(
        title=dict(text="Avg Payment (R$)", font=dict(color="#cbd5e1")),
        tickfont=dict(color="#cbd5e1")
    ),
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="City"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Total Orders")
)
fig.update_xaxes(tickangle=45)
st.plotly_chart(fig, use_container_width=True)

conn.close()
