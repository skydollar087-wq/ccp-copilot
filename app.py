import streamlit as st

# ── PAGE CONFIG ──
st.set_page_config(
    page_title="CCP Co-Pilot | GES Lesson Plans",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── GLOBAL CSS ──
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
    --gold: #D4AF37;
    --gold-light: #F0D060;
    --green: #006B3F;
    --green-dark: #004D2C;
    --black: #0A0A0A;
    --white: #F8F5EE;
    --card-bg: #111111;
    --border: rgba(212,175,55,0.25);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--black);
    color: var(--white);
}

/* Hide default streamlit elements */
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding: 0 2rem 4rem 2rem; max-width: 1200px;}

/* ── SIDEBAR ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0A1F12 0%, #050D08 100%);
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * {color: var(--white) !important;}
.sidebar-logo {
    text-align: center;
    padding: 2rem 1rem 1rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 1.5rem;
}
.sidebar-logo h1 {
    font-family: 'Playfair Display', serif;
    color: var(--gold) !important;
    font-size: 1.6rem;
    margin: 0.5rem 0 0.2rem;
}
.sidebar-logo p {
    font-size: 0.72rem;
    color: rgba(248,245,238,0.55) !important;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin: 0;
}
.nav-label {
    font-size: 0.65rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: rgba(212,175,55,0.6) !important;
    padding: 0 1rem;
    margin-bottom: 0.5rem;
    display: block;
}

/* ── HERO ── */
.hero {
    background: linear-gradient(135deg, #004D2C 0%, #0A1F12 50%, #0A0A0A 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 4rem 3rem;
    margin: 2rem 0 2.5rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(212,175,55,0.15) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-badge {
    display: inline-block;
    background: rgba(212,175,55,0.15);
    border: 1px solid var(--gold);
    color: var(--gold);
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    padding: 0.3rem 0.9rem;
    border-radius: 20px;
    margin-bottom: 1.2rem;
}
.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.2rem, 5vw, 3.5rem);
    font-weight: 900;
    color: var(--white);
    line-height: 1.15;
    margin: 0 0 1rem;
}
.hero h1 span {color: var(--gold);}
.hero p {
    font-size: 1.05rem;
    color: rgba(248,245,238,0.7);
    max-width: 580px;
    line-height: 1.7;
    margin: 0 0 2rem;
}
.hero-stats {display: flex; gap: 2.5rem; flex-wrap: wrap;}
.stat {border-left: 2px solid var(--gold); padding-left: 1rem;}
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 1.8rem;
    color: var(--gold);
    font-weight: 700;
    line-height: 1;
}
.stat-label {font-size: 0.75rem; color: rgba(248,245,238,0.5); margin-top: 0.2rem;}

/* ── SECTION HEADING ── */
.section-heading {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin: 2.5rem 0 1.5rem;
}
.section-heading h2 {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    color: var(--white);
    margin: 0;
}
.heading-line {
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, var(--border), transparent);
}

/* ── SUBJECT CARDS ── */
.subject-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
    transition: all 0.3s ease;
    cursor: pointer;
    height: 100%;
}
.subject-card:hover {border-color: var(--gold); transform: translateY(-2px);}
.subject-icon {font-size: 2.5rem; margin-bottom: 0.8rem;}
.subject-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    color: var(--white);
    margin: 0 0 0.3rem;
}
.subject-count {font-size: 0.78rem; color: rgba(212,175,55,0.8);}

/* ── PLAN CARDS ── */
.plan-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.8rem;
    margin-bottom: 1rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
}
.plan-info h3 {
    font-family: 'Playfair Display', serif;
    font-size: 1.05rem;
    color: var(--white);
    margin: 0 0 0.3rem;
}
.plan-info p {font-size: 0.8rem; color: rgba(248,245,238,0.5); margin: 0;}
.plan-badge {
    background: rgba(0,107,63,0.3);
    border: 1px solid var(--green);
    color: #4CAF82;
    font-size: 0.65rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.2rem 0.6rem;
    border-radius: 4px;
    display: inline-block;
    margin-top: 0.5rem;
}
.download-btn {
    background: linear-gradient(135deg, var(--gold), #B8960C);
    color: #000 !important;
    font-weight: 600;
    font-size: 0.82rem;
    padding: 0.6rem 1.4rem;
    border-radius: 8px;
    text-decoration: none !important;
    white-space: nowrap;
    letter-spacing: 0.05em;
}

/* ── METRICS ── */
.metric-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
}
.metric-value {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    color: var(--gold);
    font-weight: 700;
}
.metric-label {font-size: 0.78rem; color: rgba(248,245,238,0.5); margin-top: 0.3rem;}

/* ── PRICING TABLE ── */
.price-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2rem;
    text-align: center;
}
.price-card.featured {
    border-color: var(--gold);
    background: linear-gradient(135deg, #1a1400, #0A0A0A);
}
.price-tag {
    font-family: 'Playfair Display', serif;
    font-size: 2.5rem;
    color: var(--gold);
    font-weight: 900;
}
.price-period {font-size: 0.8rem; color: rgba(248,245,238,0.4);}
.price-name {
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: rgba(248,245,238,0.6);
    margin-bottom: 1rem;
}
.price-feature {
    font-size: 0.82rem;
    color: rgba(248,245,238,0.7);
    padding: 0.4rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}
.price-feature:last-of-type {border: none;}

/* ── FOOTER ── */
.footer {
    border-top: 1px solid var(--border);
    padding: 2rem 0 1rem;
    margin-top: 4rem;
    text-align: center;
}
.footer p {font-size: 0.78rem; color: rgba(248,245,238,0.3); margin: 0.2rem 0;}
.footer span {color: var(--gold);}

/* ── STREAMLIT OVERRIDES ── */
.stSelectbox > div > div {
    background: var(--card-bg) !important;
    border: 1px solid var(--border) !important;
    color: var(--white) !important;
}
.stSlider > div > div > div {background: var(--gold) !important;}
div[data-testid="metric-container"] {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem 1.2rem;
}
div[data-testid="metric-container"] label {color: rgba(248,245,238,0.5) !important;}
div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    color: var(--gold) !important;
    font-family: 'Playfair Display', serif !important;
}
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ──
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <div style="font-size:2.5rem">🎓</div>
        <h1>CCP Co-Pilot</h1>
        <p>GES Lesson Plan Platform</p>
    </div>
    <span class="nav-label">Navigation</span>
    """, unsafe_allow_html=True)

    page = st.radio(
        "",
        ["🏠  Dashboard", "📥  Download Plans", "💰  Profit Calculator", "📊  Pricing"],
        label_visibility="collapsed"
    )

    st.markdown("""
    <div style="position:absolute; bottom:2rem; left:1rem; right:1rem; 
         border-top:1px solid rgba(212,175,55,0.2); padding-top:1rem;">
        <p style="font-size:0.7rem; color:rgba(248,245,238,0.3); margin:0;">
            CCP Co-Pilot v2.0<br>Updated weekly · Ghana 🇬🇭
        </p>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════
# PAGE: DASHBOARD
# ══════════════════════════════════════════
if "Dashboard" in page:
    st.markdown("""
    <div class="hero">
        <div class="hero-badge">🇬🇭 Ghana Education Service · Certified Resource</div>
        <h1>Your Professional<br><span>Lesson Planning</span><br>Co-Pilot</h1>
        <p>Ready-made, GES-aligned lesson plans for the Common Core Programme. 
        Save hours of preparation time and teach with confidence.</p>
        <div class="hero-stats">
            <div class="stat">
                <div class="stat-num">160+</div>
                <div class="stat-label">Lesson Plans</div>
            </div>
            <div class="stat">
                <div class="stat-num">4</div>
                <div class="stat-label">Core Subjects</div>
            </div>
            <div class="stat">
                <div class="stat-num">B7–B10</div>
                <div class="stat-label">Grade Levels</div>
            </div>
            <div class="stat">
                <div class="stat-num">Weekly</div>
                <div class="stat-label">New Uploads</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Subject cards
    st.markdown("""
    <div class="section-heading">
        <h2>Available Subjects</h2>
        <div class="heading-line"></div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(4)
    subjects = [
        ("➗", "Mathematics", "40 plans available"),
        ("🔬", "Science", "40 plans available"),
        ("📖", "English", "40 plans available"),
        ("🌍", "Social Studies", "40 plans available"),
    ]
    for col, (icon, name, count) in zip(cols, subjects):
        with col:
            st.markdown(f"""
            <div class="subject-card">
                <div class="subject-icon">{icon}</div>
                <div class="subject-name">{name}</div>
                <div class="subject-count">{count}</div>
            </div>
            """, unsafe_allow_html=True)

    # Quick stats
    st.markdown("""
    <div class="section-heading" style="margin-top:2.5rem">
        <h2>Platform Overview</h2>
        <div class="heading-line"></div>
    </div>
    """, unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Total Plans", "160+", "↑ 12 this week")
    with m2:
        st.metric("Grade Levels", "4", "B7 · B8 · B9 · B10")
    with m3:
        st.metric("Subjects", "4", "Core CCP Subjects")
    with m4:
        st.metric("Format", "PDF", "Print-ready")

# ══════════════════════════════════════════
# PAGE: DOWNLOAD PLANS
# ══════════════════════════════════════════
elif "Download" in page:
    st.markdown("""
    <div style="padding:2rem 0 1rem">
        <div class="hero-badge">📥 Resource Library</div>
        <h1 style="font-family:'Playfair Display',serif; font-size:2.2rem; margin:0.8rem 0 0.5rem; color:#F8F5EE">
            Download Lesson Plans
        </h1>
        <p style="color:rgba(248,245,238,0.6); font-size:0.95rem; margin:0">
            Select your subject and grade to access GES-aligned lesson plans.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        subject = st.selectbox("📚 Subject", ["Mathematics", "Science", "English", "Social Studies"])
    with col2:
        grade = st.selectbox("🎓 Grade Level", ["B7", "B8", "B9", "B10"])

    st.markdown(f"""
    <div class="section-heading" style="margin-top:2rem">
        <h2>{subject} · {grade} Plans</h2>
        <div class="heading-line"></div>
    </div>
    """, unsafe_allow_html=True)

    terms = [("Term 1", "Weeks 1–13", "#"), ("Term 2", "Weeks 14–26", "#"), ("Term 3", "Weeks 27–39", "#")]
    for term, weeks, link in terms:
        st.markdown(f"""
        <div class="plan-card">
            <div class="plan-info">
                <h3>{subject} {grade} — {term} Complete Lesson Plans</h3>
                <p>{weeks} · PDF Format · Print Ready · GES Aligned</p>
                <span class="plan-badge">✓ Verified & Updated</span>
            </div>
            <a href="{link}" class="download-btn">⬇ Download PDF</a>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:rgba(0,107,63,0.1); border:1px solid rgba(0,107,63,0.4); 
         border-radius:10px; padding:1rem 1.5rem; margin-top:1.5rem;">
        <p style="margin:0; font-size:0.85rem; color:rgba(248,245,238,0.7);">
            📌 <strong style="color:#4CAF82">Note:</strong> 
            New lesson plans are uploaded every week. 
            Replace the <code style="color:#D4AF37">#</code> links above with your actual Google Drive or Dropbox PDF links.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════
# PAGE: PROFIT CALCULATOR
# ══════════════════════════════════════════
elif "Profit" in page:
    st.markdown("""
    <div style="padding:2rem 0 1rem">
        <div class="hero-badge">💰 Business Tool</div>
        <h1 style="font-family:'Playfair Display',serif; font-size:2.2rem; margin:0.8rem 0 0.5rem; color:#F8F5EE">
            Profit Calculator
        </h1>
        <p style="color:rgba(248,245,238,0.6); font-size:0.95rem; margin:0">
            Estimate your monthly earnings from selling CCP lesson plans.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        units = st.slider("📦 Total Units Sold", min_value=0, max_value=500, value=100, step=5)
    with col2:
        price = st.slider("💵 Price per Plan (GHS)", min_value=5, max_value=100, value=20, step=5)

    revenue = units * price
    tax = revenue * 0.15
    net_profit = revenue - tax
    margin = ((net_profit / revenue) * 100) if revenue > 0 else 0

    st.markdown("<div style='margin-top:1.5rem'/>", unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("💰 Gross Revenue", f"GHS {revenue:,.0f}")
    with m2:
        st.metric("🏛 Tax (15%)", f"GHS {tax:,.0f}")
    with m3:
        st.metric("✅ Net Profit", f"GHS {net_profit:,.0f}")
    with m4:
        st.metric("📈 Margin", f"{margin:.0f}%")

    st.markdown("""
    <div class="section-heading" style="margin-top:2.5rem">
        <h2>Earnings Projection</h2>
        <div class="heading-line"></div>
    </div>
    """, unsafe_allow_html=True)

    import pandas as pd
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    growth = [0.6, 0.7, 0.8, 0.85, 0.9, 1.0, 1.05, 1.1, 1.2, 1.3, 1.4, 1.5]
    projections = {
        "Month": months,
        "Projected Net Profit (GHS)": [round(net_profit * g) for g in growth]
    }
    df = pd.DataFrame(projections).set_index("Month")
    st.line_chart(df, use_container_width=True)

    st.markdown(f"""
    <div style="background:rgba(212,175,55,0.08); border:1px solid rgba(212,175,55,0.3); 
         border-radius:10px; padding:1.2rem 1.5rem; margin-top:1rem;">
        <p style="margin:0; font-size:0.88rem; color:rgba(248,245,238,0.75);">
            💡 At <strong style="color:#D4AF37">GHS {price}</strong> per plan and 
            <strong style="color:#D4AF37">{units} units/month</strong>, 
            you could earn <strong style="color:#D4AF37">GHS {net_profit:,.0f}</strong> net per month — 
            that's <strong style="color:#D4AF37">GHS {net_profit*12:,.0f}</strong> annually after tax.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════
# PAGE: PRICING
# ══════════════════════════════════════════
elif "Pricing" in page:
    st.markdown("""
    <div style="padding:2rem 0 1rem; text-align:center">
        <div class="hero-badge" style="display:inline-block">📊 Plans & Pricing</div>
        <h1 style="font-family:'Playfair Display',serif; font-size:2.2rem; margin:0.8rem 0 0.5rem; color:#F8F5EE">
            Choose Your Plan
        </h1>
        <p style="color:rgba(248,245,238,0.6); font-size:0.95rem; margin:0 auto; max-width:500px">
            Transparent, affordable pricing for every educator in Ghana.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top:2rem'/>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="price-card">
            <div class="price-name">Single Plan</div>
            <div class="price-tag">GHS 20</div>
            <div class="price-period">per lesson plan</div>
            <hr style="border-color:rgba(255,255,255,0.06); margin:1.2rem 0">
            <div class="price-feature">1 Subject · 1 Grade</div>
            <div class="price-feature">1 Term Plan</div>
            <div class="price-feature">PDF Download</div>
            <div class="price-feature">GES Aligned</div>
            <div class="price-feature" style="color:rgba(248,245,238,0.25)">No Bundle Discount</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="price-card featured">
            <div class="price-name" style="color:#D4AF37">Term Bundle ⭐ Popular</div>
            <div class="price-tag">GHS 50</div>
            <div class="price-period">per subject · full term</div>
            <hr style="border-color:rgba(212,175,55,0.15); margin:1.2rem 0">
            <div class="price-feature">1 Subject · All Grades</div>
            <div class="price-feature">Full Term (All Weeks)</div>
            <div class="price-feature">PDF Downloads</div>
            <div class="price-feature">GES Aligned</div>
            <div class="price-feature" style="color:#4CAF82">Save GHS 30</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="price-card">
            <div class="price-name">Full Year Pack</div>
            <div class="price-tag">GHS 150</div>
            <div class="price-period">all subjects · full year</div>
            <hr style="border-color:rgba(255,255,255,0.06); margin:1.2rem 0">
            <div class="price-feature">All 4 Subjects</div>
            <div class="price-feature">All Grades B7–B10</div>
            <div class="price-feature">All 3 Terms</div>
            <div class="price-feature">Priority Updates</div>
            <div class="price-feature" style="color:#4CAF82">Best Value · Save 60%</div>
        </div>
        """, unsafe_allow_html=True)

# ── FOOTER ──
st.markdown("""
<div class="footer">
    <p>© 2025 <span>CCP Co-Pilot</span> · Built for Ghanaian Educators 🇬🇭</p>
    <p>Aligned with the Ghana Education Service Common Core Programme</p>
</div>
""", unsafe_allow_html=True)
