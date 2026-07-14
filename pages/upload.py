import streamlit as st
from utils import extract_pdf_text
from scoring import score_resume, recommend_role
from recommender import recommend_courses
from auth_db import save_resume_history
from report import generate_report_pdf_bytes

st.set_page_config(
    page_title="Upload Resume | CareerPilot AI",
    page_icon="📄",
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

.hero, .card{
    background:rgba(255,255,255,.08);
    border:1px solid rgba(255,255,255,.12);
    backdrop-filter:blur(18px);
    border-radius:20px;
    padding:24px;
    margin-bottom:20px;
}

.badge{
    display:inline-block;
    padding:6px 12px;
    margin:4px;
    border-radius:20px;
    background:#1d4ed8;
    color:white;
    font-size:13px;
    font-weight:600;
}

.badge-red{
    background:#b91c1c;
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

username = st.session_state.get("username", "")
if not username:
    st.warning("Please login first.")
    st.stop()

st.markdown(f"""
<div class="hero">
<h1>📄 Resume Analyzer</h1>
<p>Welcome <b>{username}</b>. Upload your resume to get ATS score, role prediction and course recommendations.</p>
</div>
""", unsafe_allow_html=True)

uploaded = st.file_uploader("Choose Resume (PDF)", type=["pdf"])

if uploaded is not None:
    with st.spinner("Analyzing resume..."):
        try:
            text = extract_pdf_text(uploaded)
        except Exception as e:
            st.error(f"PDF read error: {e}")
            st.stop()

        if not text or not text.strip():
            st.error("Unable to extract text from this PDF.")
            st.info("This usually happens with scanned/image-based PDFs. Please upload a text-based PDF.")
            st.stop()

        try:
            result = score_resume(text)
            role_data = recommend_role(text)
            role = role_data["primary_recommendation"] if isinstance(role_data, dict) else role_data
            courses = recommend_courses(result["missing"])
        except Exception as e:
            st.error(f"Analysis error: {e}")
            st.stop()

    c1, c2, c3 = st.columns(3)
    c1.metric("ATS Score", f"{result['score']}%")
    c2.metric("Matched Skills", len(result["matched"]))
    c3.metric("Recommended Role", role)

    st.subheader("Matched Skills")
    if result["matched"]:
        st.markdown(" ".join([f"<span class='badge'>{i}</span>" for i in result["matched"]]), unsafe_allow_html=True)
    else:
        st.info("No matched skills found.")

    st.subheader("Missing Skills")
    if result["missing"]:
        st.markdown(" ".join([f"<span class='badge badge-red'>{i}</span>" for i in result["missing"]]), unsafe_allow_html=True)
    else:
        st.success("No missing skills detected.")

    st.subheader("Recommended Courses")
    if courses:
        for item in courses:
            st.write("•", item)
    else:
        st.write("No course recommendations available.")

    try:
        save_resume_history(username, uploaded.name, result["score"], role, result["missing"])
    except Exception as e:
        st.warning(f"History save failed: {e}")

    try:
        pdf = generate_report_pdf_bytes(
            username,
            uploaded.name,
            result["score"],
            result["verdict"],
            role,
            result["matched"],
            result["missing"]
        )

        st.download_button(
            "📥 Download PDF Report",
            pdf,
            file_name=f"{username}_career_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )
    except Exception as e:
        st.error(f"Report generation failed: {e}")