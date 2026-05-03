import streamlit as st

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Rapido Ride Profit Calculator",
    page_icon="🏍️",
    layout="centered",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;700&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #ff6b00 0%, #ff9a00 100%);
    border-radius: 18px;
    padding: 28px 32px 22px;
    margin-bottom: 28px;
    box-shadow: 0 8px 32px rgba(255,107,0,0.25);
}
.hero h1 {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2.4rem;
    font-weight: 700;
    color: #fff;
    margin: 0 0 4px;
    letter-spacing: 1px;
}
.hero p {
    color: rgba(255,255,255,0.88);
    font-size: 0.95rem;
    margin: 0;
}

/* Metric cards */
.metric-row {
    display: flex;
    gap: 14px;
    margin-bottom: 20px;
}
.card {
    flex: 1;
    background: #1a1a2e;
    border-radius: 14px;
    padding: 20px 18px 16px;
    border: 1px solid #2a2a4a;
    text-align: center;
}
.card .label {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: #8888aa;
    margin-bottom: 8px;
}
.card .value {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.85rem;
    font-weight: 700;
    color: #ff9a00;
    line-height: 1;
}
.card .unit {
    font-size: 0.8rem;
    color: #8888aa;
    margin-top: 4px;
}

/* Result Box Styles */
.result-box {
    border-radius: 16px;
    padding: 24px 28px;
    text-align: center;
    margin-top: 18px;
    border: 1.5px solid transparent;
}
.result-best { background: linear-gradient(135deg, #0f2027, #064e3b); border-color: #10b981; }
.result-good { background: linear-gradient(135deg, #0f2027, #1e3a8a); border-color: #3b82f6; }
.result-profit { background: linear-gradient(135deg, #0f2027, #1a3a1a); border-color: #22c55e; }
.result-loss { background: linear-gradient(135deg, #200f0f, #3a1a1a); border-color: #ef4444; }

.result-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2.2rem;
    font-weight: 700;
    margin-bottom: 6px;
}
.result-sub {
    font-size: 0.9rem;
    opacity: 0.8;
}

/* Section headers */
.section-label {
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.4px;
    color: #888;
    margin-bottom: 10px;
    padding-top: 6px;
}

/* Divider */
hr.fancy {
    border: none;
    border-top: 1px solid #2a2a3a;
    margin: 20px 0;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🏍️ Rapido Profit Calculator</h1>
    <p>Know your real earnings — before you accept the next ride</p>
</div>
""", unsafe_allow_html=True)

# ── Inputs ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Ride Details</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    distance = st.number_input("Distance (km)", min_value=0.1, value=8.0, step=0.5)
with col2:
    fare = st.number_input("Fare received (₹)", min_value=0.0, value=65.0, step=5.0)

st.markdown('<hr class="fancy">', unsafe_allow_html=True)
st.markdown('<div class="section-label">⚙️ Bike & Fuel Settings</div>', unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    mileage = st.number_input("Mileage (km/l)", min_value=10.0, value=45.0)
with col4:
    petrol_price = st.number_input("Petrol (₹/L)", min_value=50.0, value=103.0)

# ── Calculations ───────────────────────────────────────────────────────────────
fuel_consumed = distance / mileage
fuel_cost = fuel_consumed * petrol_price
net_profit = fare - fuel_cost
earning_per_km = net_profit / distance if distance > 0 else 0

# ── Metrics Display ────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">📊 Ride Breakdown</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="metric-row">
    <div class="card">
        <div class="label">Fuel Cost</div>
        <div class="value">₹{fuel_cost:.2f}</div>
        <div class="unit">spent</div>
    </div>
    <div class="card">
        <div class="label">Net Profit</div>
        <div class="value">₹{net_profit:.2f}</div>
        <div class="unit">take home</div>
    </div>
    <div class="card">
        <div class="label">Earning/KM</div>
        <div class="value">₹{earning_per_km:.2f}</div>
        <div class="unit">per km</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Logic for Rating & Amount in Box ─────────────────────────────────────────
if net_profit < 0:
    v_class, icon, color = "result-loss", "❌", "#ef4444"
    headline = f"- ₹{abs(net_profit):.2f} Loss"
    msg = f"Fuel costs exceed fare. Avoid this ride!"
elif earning_per_km >= 9:
    v_class, icon, color = "result-best", "🌟", "#10b981"
    headline = f"₹{net_profit:.2f} (Best Ride)"
    msg = f"Incredible! You're earning ₹{earning_per_km:.2f}/km."
elif earning_per_km >= 7:
    v_class, icon, color = "result-good", "👍", "#3b82f6"
    headline = f"₹{net_profit:.2f} (Good Ride)"
    msg = f"Solid earnings at ₹{earning_per_km:.2f}/km."
else:
    v_class, icon, color = "result-profit", "✅", "#22c55e"
    headline = f"₹{net_profit:.2f} Profit"
    msg = f"You are making a profit, but it's below ₹7/km."

# ── Render Verdict ─────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="result-box {v_class}">
    <div class="result-title" style="color:{color}">{icon} {headline}</div>
    <div class="result-sub" style="color:#ccc">{msg}</div>
</div>
""", unsafe_allow_html=True)

# ── Insights ───────────────────────────────────────────────────────────────────
with st.expander("💡 Insights"):
    st.write(f"Targeting **₹9/km**? You needed a fare of **₹{((9 * distance) + fuel_cost):.2f}** for this trip.")
    st.write(f"Targeting **₹7/km**? You needed a fare of **₹{((7 * distance) + fuel_cost):.2f}** for this trip.")
