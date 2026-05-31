import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os

st.set_page_config(
    page_title="Top Categories | Olist Analytics",
    page_icon="🏆",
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
st.markdown('<div class="badge">🏆 Catalog Performance</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">Top Product Categories</h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">Analyzing Olist\'s product catalog to find high-performing revenue and order volume leaders.</p>', unsafe_allow_html=True)

# Connect to DB
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "ecommerce.db")
conn = sqlite3.connect(DB_PATH)

# Bonus KPI 2 Query
query = """
SELECT 
    category.product_category_name_english AS category,
    ROUND(SUM(order_items.price), 2) AS total_revenue,
    COUNT(order_items.order_id) AS total_orders
FROM order_items
JOIN products ON order_items.product_id = products.product_id
JOIN category_translation AS category 
    ON products.product_category_name = category.product_category_name
GROUP BY category
ORDER BY total_revenue DESC
LIMIT 10
"""
df = pd.read_sql(query, conn)

top_cat_name = df['category'].values[0]
top_cat_revenue = df['total_revenue'].values[0]

# Display beautiful custom metric cards
st.markdown('<div class="section-title">📊 Revenue Leadership</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="metric-grid">
  <div class="metric-box">
    <div class="metric-lbl">Highest Grossing Category</div>
    <div class="metric-val" style="font-size: 1.8rem; line-height: 1.3; padding-top: 6px;">{top_cat_name.title()}</div>
  </div>
  <div class="metric-box">
    <div class="metric-lbl">Top Category Sales Value</div>
    <div class="metric-val">R$ {top_cat_revenue:,.2f}</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">🏆 Catalog Visualizations</div>', unsafe_allow_html=True)

# Horizontal bar chart
fig1 = px.bar(
    df, 
    x="total_revenue", 
    y="category",
    orientation="h",
    title="Top 10 Categories by Revenue",
    color="total_revenue",
    color_continuous_scale=["#6C63FF", "#48CAE4"], # purple to teal gradient
    labels={"total_revenue": "Total Revenue (R$)", "category": "Category"}
)
fig1.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    coloraxis_showscale=False,
    yaxis=dict(autorange="reversed", title="Category"),
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Total Revenue (R$)")
)
st.plotly_chart(fig1, use_container_width=True)

# Orders vs Revenue scatter
fig2 = px.scatter(
    df, 
    x="total_orders", 
    y="total_revenue",
    text="category",
    title="Orders vs Revenue by Category",
    labels={"total_orders": "Total Orders", "total_revenue": "Revenue (R$)"},
    color="total_revenue",
    color_continuous_scale=["#6C63FF", "#48CAE4"],
    size="total_revenue"
)
fig2.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    coloraxis_showscale=False,
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Total Orders"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Revenue (R$)")
)
fig2.update_traces(textposition="top center", textfont=dict(color="#cbd5e1", size=10))
st.plotly_chart(fig2, use_container_width=True)

conn.close()
