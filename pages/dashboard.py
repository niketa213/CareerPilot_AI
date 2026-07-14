import streamlit as st
from auth_db import fetch_history

st.set_page_config(
    page_title="Dashboard | CareerPilot AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"]{
    font-family:'Poppins',sans-serif;
}

.stApp{
    background:linear-gradient(-45deg,#0b1220,#172554,#312e81,#111827);
    background-size:400% 400%;
    animation:bg 14s ease infinite;
    color:white;
}

@keyframes bg{
    0%{background-position:0% 50%;}
    50%{background-position:100% 50%;}
    100%{background-position:0% 50%;}
}

.block-container{
    padding-top:4rem;
    max-width:1200px;
}

section[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#050816,#08111F,#0F172A);
    border-right:1px solid rgba(255,255,255,.08);
}

.sidebar-box{
    background:rgba(255,255,255,.05);
    border:1px solid rgba(255,255,255,.08);
    border-radius:20px;
    padding:18px;
    margin-bottom:16px;
    box-shadow:0 10px 25px rgba(0,0,0,.20);
}

.brand{
    font-size:28px;
    font-weight:800;
    background:linear-gradient(90deg,#38BDF8,#8B5CF6,#22C55E);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    margin-bottom:6px;
}

.brand-sub{
    color:#CBD5E1;
    font-size:13px;
    line-height:1.5;
}

.nav-title{
    font-size:14px;
    color:#94A3B8;
    margin-bottom:10px;
    text-transform:uppercase;
    letter-spacing:.8px;
}

.card{
    padding:18px;
    border-radius:18px;
    background:rgba(255,255,255,.07);
    border:1px solid rgba(255,255,255,.12);
    margin-bottom:15px;
}

.hero{
    padding:28px;
    border-radius:22px;
    background:rgba(255,255,255,.08);
    backdrop-filter:blur(18px);
    border:1px solid rgba(255,255,255,.12);
    margin-top:2rem;
    margin-bottom:25px;
}

.small{color:#cbd5e1;font-size:14px;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div class="sidebar-box">
        <div class="brand">CareerPilot AI</div>
        <div class="brand-sub">
            AI Resume Analyzer<br>
            ATS Score • Role Prediction<br>
            Career Guidance
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-box">', unsafe_allow_html=True)
    st.markdown('<div class="nav-title">Navigation</div>', unsafe_allow_html=True)
    st.page_link("main.py", label="🏠 Home")
    st.page_link("pages/login.py", label="🔐 Login")
    st.page_link("pages/register.py", label="📝 Create Account")
    st.page_link("pages/dashboard.py", label="📊 Dashboard")
    st.page_link("pages/upload.py", label="📄 Upload Resume")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-box">
        <div class="nav-title">Platform</div>
        <div style="color:#CBD5E1;font-size:14px;line-height:1.7;">
            • Resume Parsing<br>
            • ATS Analysis<br>
            • Role Prediction<br>
            • PDF Report
        </div>
    </div>
    """, unsafe_allow_html=True)

username = st.session_state.get("username", "")
if not username:
    st.warning("Please login first.")
    st.stop()

rows = fetch_history(username)
best = max([r[1] for r in rows], default=0)

st.markdown(f"""
<div class="hero">
<h1>👋 Welcome, {username}</h1>
<p class="small">Manage your resumes, ATS reports and career recommendations.</p>
</div>
""", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
with m1:
    st.metric("👤 User", username)
with m2:
    st.metric("📄 Total Resumes", len(rows))
with m3:
    st.metric("🏆 Best ATS Score", f"{best}%")

c1, c2 = st.columns([4, 1])
with c1:
    st.page_link("pages/upload.py", label="📄 Upload New Resume", use_container_width=True)
with c2:
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.pop("username", None)
        st.switch_page("main.py")

st.markdown("## 📜 Resume History")

if rows:
    for i, (file_name, ats_score, role, missing, created_at) in enumerate(rows, 1):
        st.markdown(f"""
<div class="card">
<h4>📄 Resume #{i}</h4>
<p><b>File:</b> {file_name}</p>
<p><b>ATS Score:</b> {ats_score}%</p>
<p><b>Predicted Role:</b> {role}</p>
<p><b>Missing Skills:</b> {missing if missing else "None"}</p>
<p class="small">📅 {created_at}</p>
</div>
""", unsafe_allow_html=True)
else:
    st.info("No resume history found. Upload your first resume!")

st.markdown("---")
st.markdown("<div style='text-align:center;color:#cbd5e1'>© 2026 CareerPilot AI</div>", unsafe_allow_html=True)