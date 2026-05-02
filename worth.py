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

/* Result banner */
.result-profit {
    background: linear-gradient(135deg, #0f2027, #1a3a1a);
    border: 1.5px solid #22c55e;
    border-radius: 16px;
    padding: 24px 28px;
    text-align: center;
    margin-top: 18px;
}
.result-loss {
    background: linear-gradient(135deg, #200f0f, #3a1a1a);
    border: 1.5px solid #ef4444;
    border-radius: 16px;
    padding: 24px 28px;
    text-align: center;
    margin-top: 18px;
}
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
    distance = st.number_input(
        "Distance traveled (km)",
        min_value=0.1, max_value=200.0,
        value=8.0, step=0.5,
        help="Total distance of the ride"
    )
with col2:
    fare = st.number_input(
        "Fare received (₹)",
        min_value=0.0, max_value=5000.0,
        value=65.0, step=5.0,
        help="Amount paid by the rider"
    )

st.markdown('<hr class="fancy">', unsafe_allow_html=True)
st.markdown('<div class="section-label">⚙️ Bike & Fuel Settings</div>', unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    mileage = st.number_input(
        "Bike mileage (km/l)",
        min_value=10.0, max_value=100.0,
        value=45.0, step=1.0,
        help="Fuel efficiency of your bike"
    )
with col4:
    petrol_price = st.number_input(
        "Petrol price (₹/litre)",
        min_value=50.0, max_value=200.0,
        value=103.0, step=0.5,
        help="Current petrol price in your city"
    )

# ── Calculations ───────────────────────────────────────────────────────────────
fuel_consumed = distance / mileage          # litres
fuel_cost     = fuel_consumed * petrol_price  # ₹
net_profit    = fare - fuel_cost

is_profit = net_profit >= 0

# ── Result Cards ───────────────────────────────────────────────────────────────
st.markdown('<hr class="fancy">', unsafe_allow_html=True)
st.markdown('<div class="section-label">📊 Ride Breakdown</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="metric-row">
    <div class="card">
        <div class="label">Fuel Used</div>
        <div class="value">{fuel_consumed:.3f}</div>
        <div class="unit">litres</div>
    </div>
    <div class="card">
        <div class="label">Fuel Cost</div>
        <div class="value">₹{fuel_cost:.2f}</div>
        <div class="unit">at ₹{petrol_price}/l</div>
    </div>
    <div class="card">
        <div class="label">Fare Received</div>
        <div class="value">₹{fare:.2f}</div>
        <div class="unit">from rider</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Verdict ────────────────────────────────────────────────────────────────────
if is_profit:
    verdict_class = "result-profit"
    icon  = "✅"
    title_color = "#22c55e"
    headline = f"+ ₹{net_profit:.2f} Profit"
    sub = f"This ride is worth taking! You earn ₹{net_profit:.2f} after fuel for {distance} km."
else:
    verdict_class = "result-loss"
    icon  = "❌"
    title_color = "#ef4444"
    headline = f"- ₹{abs(net_profit):.2f} Loss"
    sub = f"Skip this ride if you can. Fuel costs exceed fare by ₹{abs(net_profit):.2f} over {distance} km."

st.markdown(f"""
<div class="{verdict_class}">
    <div class="result-title" style="color:{title_color}">{icon} {headline}</div>
    <div class="result-sub" style="color:#ccc">{sub}</div>
</div>
""", unsafe_allow_html=True)

# ── Tip ────────────────────────────────────────────────────────────────────────
st.markdown("")
breakeven_fare = fuel_cost
breakeven_dist = fare / (petrol_price / mileage)

with st.expander("💡 Tips & Break-even Info"):
    st.markdown(f"""
    - **Minimum fare needed** to break even on this {distance} km ride: **₹{breakeven_fare:.2f}**
    - **Maximum distance** you can cover profitably with ₹{fare:.0f} fare: **{breakeven_dist:.1f} km**
    - Increasing mileage by servicing your bike regularly can significantly improve profits.
    - Surge pricing rides are generally more worth it for longer distances.
    """)
