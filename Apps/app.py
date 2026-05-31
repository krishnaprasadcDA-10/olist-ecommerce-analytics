import streamlit as st
import sqlite3
import pandas as pd
import os

st.set_page_config(
    page_title="Olist Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Connect to DB for live stats
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "ecommerce.db")
conn = sqlite3.connect(DB_PATH)
total_orders = pd.read_sql("SELECT COUNT(*) AS c FROM orders", conn)['c'].values[0]
total_revenue = pd.read_sql("SELECT ROUND(SUM(payment_value),2) AS r FROM payments", conn)['r'].values[0]
total_customers = pd.read_sql("SELECT COUNT(DISTINCT customer_id) AS c FROM customers", conn)['c'].values[0]
total_sellers = pd.read_sql("SELECT COUNT(*) AS c FROM sellers", conn)['c'].values[0]
conn.close()

# ── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
#MainMenu {visibility:hidden;}
footer     {visibility:hidden;}
header     {visibility:hidden;}
.block-container {padding-top:0 !important; max-width:100% !important;}

body {
    background: linear-gradient(135deg,#060612 0%,#0a0118 60%,#000510 100%);
}

.hero-wrap {
    background: radial-gradient(ellipse at 10% 60%, rgba(108,99,255,.22) 0%, transparent 52%),
                radial-gradient(ellipse at 90% 15%, rgba(72,202,228,.18) 0%, transparent 50%),
                linear-gradient(160deg, #060612 0%, #0a0118 55%, #000d20 100%);
    padding: 80px 40px 60px 40px;
    text-align: center;
}

/* badge */
.badge {
    display:inline-block;
    background:rgba(108,99,255,.15);
    border:1px solid rgba(108,99,255,.45);
    color:#a78bfa;
    padding:.4rem 1.4rem;
    border-radius:50px;
    font-size:.78rem;
    letter-spacing:.14em;
    font-weight:600;
    text-transform:uppercase;
    margin-bottom:28px;
}

/* headline */
.hero-title {
    font-size: clamp(2.8rem,6vw,5.2rem);
    font-weight:900;
    line-height:1.08;
    background: linear-gradient(135deg,#fff 0%,#c4b5fd 45%,#48cae4 100%);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    background-clip:text;
    margin:0 0 20px 0;
    letter-spacing:-.025em;
}

/* subtitle */
.hero-sub {
    font-size:1.15rem;
    color:#94a3b8;
    max-width:580px;
    margin:0 auto 36px auto;
    line-height:1.78;
}

/* tech pills row */
.pills { display:flex; gap:10px; justify-content:center; flex-wrap:wrap; margin-bottom:48px; }
.pill  {
    background:rgba(255,255,255,.05);
    border:1px solid rgba(255,255,255,.1);
    color:#cbd5e1;
    padding:.38rem 1.1rem;
    border-radius:50px;
    font-size:.82rem;
    font-weight:500;
}

/* stat cards */
.stats { display:flex; gap:14px; justify-content:center; flex-wrap:wrap; margin-bottom:56px; }
.s-card {
    background:rgba(255,255,255,.04);
    border:1px solid rgba(255,255,255,.08);
    border-radius:20px;
    padding:24px 28px;
    min-width:170px;
    flex:1;
    max-width:210px;
    transition:transform .3s,border-color .3s,box-shadow .3s;
}
.s-card:hover {
    transform:translateY(-7px);
    border-color:rgba(108,99,255,.5);
    box-shadow:0 20px 50px rgba(108,99,255,.18);
}
.s-val {
    font-size:2.1rem;
    font-weight:800;
    background:linear-gradient(135deg,#a78bfa,#48cae4);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    background-clip:text;
}
.s-lbl {
    font-size:.72rem;
    color:#64748b;
    margin-top:6px;
    letter-spacing:.1em;
    text-transform:uppercase;
    font-weight:600;
}

/* section label */
.section-lbl {
    font-size:.8rem;
    color:#475569;
    letter-spacing:.12em;
    text-transform:uppercase;
    margin-bottom:24px;
}

/* feature cards */
.f-card {
    background:rgba(255,255,255,.025);
    border:1px solid rgba(255,255,255,.07);
    border-radius:18px;
    padding:22px 18px;
    text-align:left;
    transition:border-color .3s,transform .3s;
    height: 155px;
    margin-bottom: 12px;
}
.f-card:hover { border-color:rgba(108,99,255,.4); transform:translateY(-4px); }
.f-icon { font-size:1.7rem; margin-bottom:10px; }
.f-name { font-size:.93rem; font-weight:700; color:#e2e8f0; margin-bottom:6px; }
.f-desc { font-size:.77rem; color:#64748b; line-height:1.6; }

/* Style page links to look like premium buttons */
div[data-testid="stPageLink"] {
    margin-top: -6px;
    margin-bottom: 24px;
}
div[data-testid="stPageLink"] a {
    background: linear-gradient(135deg, rgba(108,99,255,0.12) 0%, rgba(72,202,228,0.12) 100%) !important;
    border: 1px solid rgba(108,99,255,0.25) !important;
    border-radius: 12px !important;
    padding: 10px 16px !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    justify-content: center !important;
    display: flex !important;
    text-decoration: none !important;
}
div[data-testid="stPageLink"] a:hover {
    background: linear-gradient(135deg, rgba(108,99,255,0.25) 0%, rgba(72,202,228,0.25) 100%) !important;
    border-color: rgba(72,202,228,0.7) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(108,99,255,0.25) !important;
}
div[data-testid="stPageLink"] span {
    color: #48cae4 !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.03em !important;
}

/* footer hint */
.hint { color:#334155; font-size:.83rem; letter-spacing:.06em; margin-top: 16px; }
</style>
""", unsafe_allow_html=True)

# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-wrap">', unsafe_allow_html=True)

st.markdown('<div class="badge">✦ Portfolio Project &nbsp;·&nbsp; Data Analytics</div>', unsafe_allow_html=True)

st.markdown('<h1 class="hero-title">Olist E-Commerce<br>Analytics Dashboard</h1>', unsafe_allow_html=True)

st.markdown("""
<p class="hero-sub">
  Transforming <strong style="color:#a78bfa">100,000+ Brazilian e-commerce orders</strong>
  into actionable business insights — built end-to-end with Python, SQL &amp; Streamlit.
</p>
""", unsafe_allow_html=True)

st.markdown("""
<div class="pills">
  <span class="pill">🐍 Python ETL</span>
  <span class="pill">🗄️ SQLite</span>
  <span class="pill">📊 Plotly Charts</span>
  <span class="pill">⚡ Streamlit</span>
  <span class="pill">🐼 Pandas</span>
</div>
""", unsafe_allow_html=True)

# ── Live stat cards ───────────────────────────────────────────────────────────
st.markdown(f"""
<div class="stats">
  <div class="s-card">
    <div class="s-val">{total_orders:,}</div>
    <div class="s-lbl">Total Orders</div>
  </div>
  <div class="s-card">
    <div class="s-val">R$ {total_revenue/1_000_000:.1f}M</div>
    <div class="s-lbl">Total Revenue</div>
  </div>
  <div class="s-card">
    <div class="s-val">{total_customers:,}</div>
    <div class="s-lbl">Customers</div>
  </div>
  <div class="s-card">
    <div class="s-val">{total_sellers:,}</div>
    <div class="s-lbl">Sellers</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Feature grid ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-lbl">— Explore the Analysis —</div>', unsafe_allow_html=True)

# Build a grid using columns
grid_col1, grid_col2, grid_col3 = st.columns(3)

with grid_col1:
    st.markdown("""
    <a href="Weekday_vs_Weekend" target="_self" style="text-decoration: none; color: inherit;">
      <div class="f-card">
        <div class="f-icon">📅</div>
        <div class="f-name">Weekday vs Weekend</div>
        <div class="f-desc">Order patterns and revenue split across weekdays and weekends</div>
      </div>
    </a>
    """, unsafe_allow_html=True)
    st.page_link("pages/1_Weekday_vs_Weekend.py", label="Open Weekday vs Weekend", icon="📅")

with grid_col2:
    st.markdown("""
    <a href="Review_and_Payment" target="_self" style="text-decoration: none; color: inherit;">
      <div class="f-card">
        <div class="f-icon">⭐</div>
        <div class="f-name">Review &amp; Payment</div>
        <div class="f-desc">5-star reviews paired with credit card payment behaviour</div>
      </div>
    </a>
    """, unsafe_allow_html=True)
    st.page_link("pages/2_Review_and_Payment.py", label="Open Review & Payment", icon="⭐")

with grid_col3:
    st.markdown("""
    <a href="Delivery_Analysis" target="_self" style="text-decoration: none; color: inherit;">
      <div class="f-card">
        <div class="f-icon">📦</div>
        <div class="f-name">Delivery Analysis</div>
        <div class="f-desc">How delivery speed directly impacts customer review scores</div>
      </div>
    </a>
    """, unsafe_allow_html=True)
    st.page_link("pages/3_Delivery_Analysis.py", label="Open Delivery Analysis", icon="📦")

# Row 2
st.write("") # small spacing
grid_col4, grid_col5, grid_col6 = st.columns(3)

with grid_col4:
    st.markdown("""
    <a href="Sao_Paulo_Market" target="_self" style="text-decoration: none; color: inherit;">
      <div class="f-card">
        <div class="f-icon">🏙️</div>
        <div class="f-name">São Paulo Market</div>
        <div class="f-desc">Pricing and payment insights from Brazil's biggest city</div>
      </div>
    </a>
    """, unsafe_allow_html=True)
    st.page_link("pages/4_Sao_Paulo_Market.py", label="Open São Paulo Market", icon="🏙️")

with grid_col5:
    st.markdown("""
    <a href="Revenue_Trends" target="_self" style="text-decoration: none; color: inherit;">
      <div class="f-card">
        <div class="f-icon">📈</div>
        <div class="f-name">Revenue Trends</div>
        <div class="f-desc">Monthly revenue and order volume growth from 2016–2018</div>
      </div>
    </a>
    """, unsafe_allow_html=True)
    st.page_link("pages/5_Revenue_Trends.py", label="Open Revenue Trends", icon="📈")

with grid_col6:
    st.markdown("""
    <a href="Top_Categories" target="_self" style="text-decoration: none; color: inherit;">
      <div class="f-card">
        <div class="f-icon">🏆</div>
        <div class="f-name">Top Categories</div>
        <div class="f-desc">Highest-revenue product categories ranked by total sales</div>
      </div>
    </a>
    """, unsafe_allow_html=True)
    st.page_link("pages/6_Top_Categories.py", label="Open Top Categories", icon="🏆")


st.markdown('<p class="hint">← Or use the sidebar to navigate between analysis pages</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)  # close hero-wrap


st.sidebar.success("Select a page above to begin.")

