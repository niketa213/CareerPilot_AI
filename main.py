import streamlit as st
from auth_db import init_db

st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"]{
    font-family:'Poppins',sans-serif;
}

.stApp{
    background:linear-gradient(-45deg,#050816,#0F172A,#172554,#1E1B4B);
    background-size:400% 400%;
    animation:bgMove 14s ease infinite;
    color:white;
}

@keyframes bgMove{
    0%{background-position:0% 50%;}
    50%{background-position:100% 50%;}
    100%{background-position:0% 50%;}
}

.block-container{
    max-width:1280px;
    padding-top:6rem;
    padding-left:2rem;
    padding-right:2rem;
    padding-bottom:2rem;
}

section[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#050816,#08111F,#0F172A);
    border-right:1px solid rgba(255,255,255,.08);
}

[data-testid="stSidebar"] .block-container{
    padding-top:1rem;
    padding-left:1rem;
    padding-right:1rem;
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

.nav-link{
    display:block;
    padding:14px 16px;
    margin-bottom:10px;
    border-radius:14px;
    text-decoration:none;
    color:white;
    background:rgba(255,255,255,.04);
    border:1px solid rgba(255,255,255,.06);
    transition:.25s;
    font-weight:600;
}

.nav-link:hover{
    transform:translateX(4px);
    background:linear-gradient(90deg, rgba(37,99,235,.35), rgba(124,58,237,.35));
    border-color:rgba(96,165,250,.35);
    box-shadow:0 10px 25px rgba(37,99,235,.18);
}

.hero{
    max-width:1150px;
    margin:auto;
    padding:60px;
    border-radius:28px;
    background:rgba(255,255,255,.08);
    border:1px solid rgba(255,255,255,.10);
    backdrop-filter:blur(20px);
    box-shadow:0 25px 70px rgba(0,0,0,.35);
    text-align:center;
}

.title{
    font-size:62px;
    font-weight:800;
    line-height:1.2;
    background:linear-gradient(90deg,#38BDF8,#8B5CF6,#22C55E);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.sub{
    font-size:22px;
    color:#D1D5DB;
    margin-top:12px;
    font-weight:500;
}

.desc{
    font-size:17px;
    line-height:1.9;
    color:#CBD5E1;
    margin-top:20px;
}

.card{
    padding:25px;
    border-radius:20px;
    background:rgba(255,255,255,.08);
    border:1px solid rgba(255,255,255,.12);
    transition:.35s;
    text-align:center;
    min-height:155px;
    cursor:pointer;
}

.card:hover{
    transform:translateY(-8px);
    box-shadow:0 15px 35px rgba(59,130,246,.30);
}

.stButton>button{
    width:100%;
    height:52px;
    border:none;
    border-radius:14px;
    font-size:18px;
    font-weight:700;
    background:linear-gradient(90deg,#2563EB,#7C3AED);
    color:white;
    transition:.3s;
}

.stButton>button:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 25px rgba(37,99,235,.35);
}

.footer{
    text-align:center;
    margin-top:50px;
    color:#94A3B8;
    font-size:15px;
}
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

st.markdown('''
<div class="hero">
    <div style="font-size:72px;">🤖</div>
    <div class="title">CareerPilot AI</div>
    <div class="sub">AI Resume Analyzer • ATS Score • Career Prediction</div>
    <div class="desc">
        Upload your resume, analyze your skills, predict the best job role,
        identify missing skills and receive personalized course recommendations.
    </div>
</div>
''', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    """
    <h2 style='text-align:center;color:white'>
        ✨ Platform Features
    </h2>
    <p style='text-align:center;color:#CBD5E1'>
        Everything you need to analyze your resume and improve your career.
    </p>
    """,
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="card">
        <h2>📄</h2>
        <h3>Resume Analysis</h3>
        <p>
            Upload your resume and automatically extract
            skills, education, projects and experience.
        </p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="card">
        <h2>🎯</h2>
        <h3>Career Prediction</h3>
        <p>
            AI predicts the best matching career role
            based on your resume.
        </p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="card">
        <h2>📚</h2>
        <h3>Learning Path</h3>
        <p>
            Find missing skills and receive
            personalized course recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

d1, d2, d3 = st.columns(3)

with d1:
    st.markdown("""
    <div class="card">
        <h2>📊</h2>
        <h3>ATS Score</h3>
        <p>
            Measure your resume compatibility
            with Applicant Tracking Systems.
        </p>
    </div>
    """, unsafe_allow_html=True)

with d2:
    st.markdown("""
    <div class="card">
        <h2>🤖</h2>
        <h3>Machine Learning</h3>
        <p>
            Multiple ML models are used
            for career prediction.
        </p>
    </div>
    """, unsafe_allow_html=True)

with d3:
    st.markdown("""
    <div class="card">
        <h2>📄</h2>
        <h3>PDF Report</h3>
        <p>
            Download a beautiful resume
            analysis report instantly.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<h2 style='text-align:center;color:white'>
    🚀 Start Your Journey
</h2>
<p style='text-align:center;color:#CBD5E1'>
    Login to analyze your resume or create a new account.
</p>
""", unsafe_allow_html=True)

x, y = st.columns(2)

with x:
    st.page_link(
        "pages/login.py",
        label="🔐 Login",
        use_container_width=True
    )

with y:
    st.page_link(
        "pages/register.py",
        label="📝 Create Account",
        use_container_width=True
    )

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<div style="
background:rgba(255,255,255,.06);
border:1px solid rgba(255,255,255,.10);
border-radius:20px;
padding:35px;
text-align:center;
">
    <h2 style="color:white;margin-bottom:10px;">🌟 Why CareerPilot AI?</h2>
    <p style="color:#CBD5E1;font-size:17px;line-height:1.8;">
        CareerPilot AI helps students and job seekers improve their resumes using Artificial Intelligence.
        It calculates ATS Score, predicts the best career role, identifies missing skills,
        recommends learning resources, and generates professional PDF reports.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.info("📄 Resume Parsing")
with col2:
    st.info("🎯 Role Prediction")
with col3:
    st.info("📊 ATS Analysis")
with col4:
    st.info("📚 Learning Path")

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    <hr style="border:1px solid rgba(255,255,255,.08);">
    <h3 style="color:white;">🤖 CareerPilot AI</h3>
    <p>AI Powered Resume Analyzer & Career Guidance Platform</p>
    <p>Built with ❤️ using Streamlit, Python & Machine Learning</p>
    <p>© 2026 CareerPilot AI • All Rights Reserved</p>
</div>
""", unsafe_allow_html=True)