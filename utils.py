import streamlit as st
import base64
import os

def inject_custom_css():
    st.markdown("""
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0" />
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;700;900&display=swap');
        
        :root { --primary-color: #1E3A8A; --text-color: #1F2937; --bg-color: #FFFFFF; }

        /* GLOBAL RESET */
        [data-testid="stAppViewContainer"] { background-color: var(--bg-color) !important; }
        [data-testid="stHeader"] { background-color: transparent !important; }
        [data-testid="stDecoration"] { visibility: hidden !important; }

        /* 1. LAYOUT */
        .block-container {
            padding-top: 1rem !important; 
            padding-bottom: 0rem !important;
            padding-left: 3rem !important;
            padding-right: 3rem !important;
            max-width: 100% !important;
        }
        [data-testid="stSidebarUserContent"] { padding-top: 2rem !important; }

        /* 2. TYPOGRAPHY */
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Outfit', sans-serif !important;
            font-weight: 900 !important; 
            color: #1E3A8A !important;   
            letter-spacing: -0.5px !important;
        }
        p, li, label, textarea, div, input {
            font-family: 'Outfit', sans-serif !important;
            color: #1F2937; 
        }
        
        /* 3. INPUTS & UPLOADER */
        [data-testid="stTextInput"] > div > div,
        [data-testid="stPasswordInput"] > div > div,
        [data-testid="stSelectbox"] > div > div,
        [data-testid="stTextArea"] > div > div {
            background-color: #FFFFFF !important; 
            border: 1px solid #D1D5DB !important; 
            border-radius: 10px !important;
            color: #1F2937 !important; 
            box-shadow: none !important;
        }
        [data-testid="stTextInput"] input, [data-testid="stPasswordInput"] input, [data-testid="stTextArea"] textarea {
            color: #000000 !important; -webkit-text-fill-color: #000000 !important;
        }
        [data-testid="stFileUploaderDropzone"] {
            background-color: #FFFFFF !important; border: 2px dashed #D1D5DB !important; border-radius: 12px !important; padding: 20px !important;
        }
        [data-testid="stUploadedFileItem"] {
             background-color: #F3F4F6 !important; border: 1px solid #E5E7EB !important;
        }
        [data-testid="stUploadedFileItem"] div, [data-testid="stUploadedFileItem"] span, [data-testid="stUploadedFileItem"] small {
             color: #000000 !important; -webkit-text-fill-color: #000000 !important; font-weight: 600 !important;
        }
        [data-testid="stUploadedFileItem"] svg { fill: #4B5563 !important; }

        /* 4. EXPANDERS (White Background Fix) */
        [data-testid="stExpander"] {
            background-color: #FFFFFF !important;
            border: 1px solid #E5E7EB !important;
            border-radius: 12px !important;
            box-shadow: none !important;
        }
        [data-testid="stExpanderDetails"] {
            background-color: #FFFFFF !important;
            color: #1F2937 !important;
            border-top: 1px solid #E5E7EB;
        }
        [data-testid="stExpander"] summary {
            background-color: #F8FAFC !important;
            color: #1E3A8A !important;
            font-weight: 700 !important;
            border-radius: 12px !important;
        }
        [data-testid="stExpander"] summary:hover {
            color: #1E3A8A !important;
            background-color: #EFF6FF !important;
        }
        [data-testid="stExpander"] summary svg { fill: #1E3A8A !important; }

        /* 5. SIDEBAR */
        section[data-testid="stSidebar"] { background-color: #1E3A8A !important; border-right: 1px solid #E5E7EB; }
        section[data-testid="stSidebar"] > div { background-color: #1E3A8A !important; }
        
        section[data-testid="stSidebar"] button {
            background-color: #FFFFFF !important; color: #1E3A8A !important; border: none !important; border-radius: 8px !important;
            width: 100% !important; height: 55px !important; margin-top: 10px !important;
            font-weight: 700 !important; display: flex !important; justify-content: center !important; align-items: center !important;
        }
        section[data-testid="stSidebar"] button p { color: #1E3A8A !important; }
        section[data-testid="stSidebar"] button:hover { background-color: #F3F4F6 !important; transform: scale(1.02); }
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] p, [data-testid="stSidebar"] span { color: #FFFFFF !important; }
        [data-testid="stSidebarCollapsedControl"] { display: none !important; }

        /* 6. BUTTONS */
        [data-testid="stAppViewContainer"] button {
            background-color: transparent !important; color: #1E3A8A !important; border: none !important; box-shadow: none !important;
        }
        [data-testid="stAppViewContainer"] .btn-primary { 
            background-color: #1E3A8A !important; color: #FFFFFF !important; border: 2px solid #1E3A8A !important; border-radius: 50px !important;
        }
        [data-testid="stAppViewContainer"] .btn-primary p { color: #FFFFFF !important; }
        [data-testid="stAppViewContainer"] .btn-secondary { 
            background-color: #FFFFFF !important; color: #1E3A8A !important; border: 2px solid #1E3A8A !important; border-radius: 50px !important;
        }
        [data-testid="stAppViewContainer"] .btn-secondary p { color: #1E3A8A !important; }
        [data-testid="stAppViewContainer"] .nav-link:hover p { color: #1E3A8A !important; }

        /* 7. INFO BOXES (For Company Page - White Cards) */
        .info-box {
            background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 16px;
            padding: 30px;
            text-align: center;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            height: 100%;
            transition: transform 0.2s;
        }
        .info-box:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 15px rgba(0,0,0,0.1);
            border-color: #1E3A8A;
        }
        .info-box h3 { font-size: 20px !important; margin: 15px 0 10px 0 !important; }
        .info-box p { font-size: 15px !important; color: #4B5563 !important; }
        .info-icon { font-size: 40px !important; color: #1E3A8A !important; background: #EFF6FF; padding: 15px; border-radius: 50%; }

        /* 8. JOB BOXES (RESTORED - For Dashboard Blue Cards) */
        .job-box {
            background: #1E3A8A !important;
            border-radius: 16px;
            padding: 30px 20px;
            text-align: center;
            color: white !important;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            height: 100%;
        }
        .job-box .material-symbols-outlined { 
            color: #FFFFFF !important; 
            font-size: 48px !important; 
            display: block; 
            margin: 0 auto 10px auto; 
        }
        .job-title { color: #FFFFFF !important; font-weight: 800 !important; font-size: 1.4rem !important; margin: 0 !important;}
        .job-count { color: #BFDBFE !important; margin: 0 !important;}

        /* BRANDING */
        .brand-text { font-family: 'Outfit', sans-serif !important; font-weight: 800 !important; font-size: 28px !important; color: #1E3A8A !important; line-height: 1.0 !important; }
        .brand-tagline { font-family: 'Outfit', sans-serif !important; font-size: 14px !important; font-weight: 500 !important; color: #6B7280 !important; }
        .material-symbols-outlined { color: #1E3A8A !important; font-size: 24px; }
        
        #MainMenu {visibility: hidden;} footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

def inject_js():
    js_script = """
    <script>
        function styleButtons() {
            const buttons = window.parent.document.querySelectorAll('[data-testid="stAppViewContainer"] button');
            buttons.forEach(btn => {
                const txt = btn.innerText.trim();
                if (txt === "Recruiter Login" || txt === "Admin Login" || txt === "Login" || txt === "Run ATS Analysis" || txt === "Back to Home" || txt === "Start Exam" || txt.includes("Send") || txt.includes("Delete")) {
                    btn.classList.add("btn-primary");
                } 
                else if (txt === "Candidate Login" || txt === "Start Exam" || txt.includes("Back")) {
                    btn.classList.add("btn-secondary");
                }
                else if (txt === "Company" || txt === "How it works" || txt === "Help Center") {
                    btn.classList.add("nav-link");
                }
            });
        }
        styleButtons();
        setTimeout(styleButtons, 300);
        setInterval(styleButtons, 1000);
    </script>
    """
    st.components.v1.html(js_script, height=0)

def get_img_as_base64(file_path):
    try:
        with open(file_path, "rb") as f: data = f.read()
        return base64.b64encode(data).decode()
    except: return None

def render_navbar():
    c1, c2, c3 = st.columns([2, 3, 1.2])
    with c1:
        logo_html = ""
        if os.path.exists("logo.png"):
            img_b64 = get_img_as_base64("logo.png")
            if img_b64:
                logo_html = f'<img src="data:image/png;base64,{img_b64}" width="80" style="border-radius: 8px;">'
        st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 12px; padding-top: 5px; cursor: pointer;">
            {logo_html}
            <div style="display: flex; flex-direction: column;">
                <span class="brand-text">Ur'HR</span>
                <span class="brand-tagline">hiring made easy</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        nc1, nc2, nc3 = st.columns(3)
        with nc1: 
            if st.button("Company", key="nav_co"): st.session_state['page'] = 'COMPANY'; st.rerun()
        with nc2: 
            if st.button("How it works", key="nav_how"): st.session_state['page'] = 'HOW_IT_WORKS'; st.rerun()
        with nc3: 
            if st.button("Help Center", key="nav_help"): st.session_state['page'] = 'HELP_CENTER'; st.rerun()
    with c3:
        if st.button("Admin Login", key="nav_login", use_container_width=True):
            st.session_state['page'] = 'HR_LOGIN'; st.rerun()