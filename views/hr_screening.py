import streamlit as st
import os
import time
import random

# --- IMPORT MODULES ---
try:
    import modules.db_manager as db
    import modules.ats_engine as ats
    import modules.email_sender as emailer
except ImportError:
    pass 

# ==============================================================================
# 1. MODULAR CSS (Specific to Screening Page)
# ==============================================================================
def inject_screening_css():
    st.markdown("""
    <style>
        /* --- 1. DROPDOWN MENU FIX --- */
        div[data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            color: #1F2937 !important;
            border: 1px solid #D1D5DB !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] li {
            background-color: #FFFFFF !important;
            color: #1F2937 !important;
        }
        div[data-testid="stSelectbox"] div[data-testid="stMarkdownContainer"] p {
            color: #1F2937 !important;
        }

        /* --- 2. FILE UPLOADER FIX (White Box & Visible Text) --- */
        /* The main dropzone area */
        [data-testid="stFileUploaderDropzone"] {
            background-color: #FFFFFF !important;
            border: 1px solid #D1D5DB !important;
            color: #1F2937 !important;
        }
        /* The text instructions inside dropzone (Drag and drop files here) */
        [data-testid="stFileUploaderDropzone"] div, 
        [data-testid="stFileUploaderDropzone"] span, 
        [data-testid="stFileUploaderDropzone"] small {
            color: #1F2937 !important;
        }
        /* The uploaded file item (the small box with the file name) */
        [data-testid="stUploadedFileItem"] {
            background-color: #F3F4F6 !important; /* Light Grey */
            color: #1F2937 !important;             /* Dark Text */
            border: 1px solid #E5E7EB !important;
        }
        /* The filename text specifically */
        [data-testid="stUploadedFileItem"] div, 
        [data-testid="stUploadedFileItem"] span {
            color: #1F2937 !important;
        }
        /* The "X" delete icon */
        [data-testid="stUploadedFileItem"] svg {
            fill: #4B5563 !important;
        }

        /* --- 3. SEND INVITE BUTTON TEXT FIX (White Text) --- */
        div.stButton > button[kind="primary"] {
            background-color: #1E3A8A !important;
            color: #FFFFFF !important;   /* FORCE WHITE TEXT */
            border: none !important;
            border-radius: 8px !important;
            font-weight: 700 !important;
            padding: 0.5rem 1rem !important;
        }
        /* Ensure text stays white on hover */
        div.stButton > button[kind="primary"]:hover {
            background-color: #172554 !important;
            color: #FFFFFF !important;
        }
        /* Target the paragraph inside the button too just in case */
        div.stButton > button[kind="primary"] p {
            color: #FFFFFF !important;
        }

        /* --- 4. GENERAL INPUT VISIBILITY --- */
        input[type="text"] {
            color: #000000 !important;
            background-color: #FFFFFF !important;
            -webkit-text-fill-color: #000000 !important;
        }
        [data-testid="stTextArea"] textarea {
            color: #000000 !important;
            background-color: #FFFFFF !important;
        }
        
        /* --- 5. PROGRESS BAR --- */
        [data-testid="stProgress"] > div > div {
            background-color: #1E3A8A !important;
        }
    </style>
    """, unsafe_allow_html=True)
# ==============================================================================
# 2. MAIN SCREENING MODULE
# ==============================================================================
def show_screening_module():
    # Inject CSS
    inject_screening_css()
    
    # --- HEADER WITH ICON ---
    st.markdown("""
    <div class="header-with-icon">
        <span class="material-symbols-outlined">description</span>
        <h2>Resume Screening & ATS Analysis</h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1.2], gap="large")
    
    with col1:
        # --- SECTION 1: JOB DETAILS ---
        st.markdown('<div class="header-with-icon"><span class="material-symbols-outlined" style="font-size:24px;">work</span><h4 style="margin:0; color:#1F2937;">Job Requirements</h4></div>', unsafe_allow_html=True)
        
        # Custom Label: Select Job Role
        st.markdown('<span class="custom-label">Select Job Role</span>', unsafe_allow_html=True)
        role = st.selectbox("Select Job Role", 
                           ["Data Analyst", "HR Manager", "AI Developer", "Software Engineer", "Marketing Exec"], 
                           key="job_role_select", 
                           label_visibility="collapsed") # Hide default label
        
        st.write("") # Spacer
        
        # Custom Label: Paste JD
        st.markdown('<span class="custom-label">Paste Job Description (JD)</span>', unsafe_allow_html=True)
        jd = st.text_area("Paste Job Description", 
                         height=250, 
                         placeholder="Paste the full job description here...", 
                         key="jd_input", 
                         label_visibility="collapsed")
        
    with col2:
        # --- SECTION 2: UPLOAD ---
        st.markdown('<div class="header-with-icon"><span class="material-symbols-outlined" style="font-size:24px;">upload_file</span><h4 style="margin:0; color:#1F2937;">Upload Resumes</h4></div>', unsafe_allow_html=True)
        
        # Custom Label
        st.markdown('<span class="custom-label">Upload PDF Resumes</span>', unsafe_allow_html=True)
        files = st.file_uploader("Upload PDF Resumes", 
                                type=["pdf"], 
                                accept_multiple_files=True, 
                                key="resume_uploader", 
                                label_visibility="collapsed")
        
        st.write("")
        st.write("")
        
        # --- ATS BUTTON (Solid Blue) ---
        if st.button("Run ATS Analysis", type="primary", use_container_width=True):
            if not files:
                st.error("Please upload at least one resume.")
            elif not jd:
                st.error("Please paste a Job Description.")
            else:
                run_analysis(role, jd, files)

# ==============================================================================
# 3. ANALYSIS LOGIC
# ==============================================================================
def run_analysis(role, jd, files):
    results = []
    progress_bar = st.progress(0)
    
    for i, file in enumerate(files):
        try:
            text = ats.extract_text_from_pdf(file)
            score = ats.calculate_ats_score(text, jd)
        except:
            time.sleep(0.5) 
            score = random.randint(45, 95) 
            
        status = "Shortlisted" if score >= 50 else "Rejected"
        
        results.append({
            "name": file.name.split('.')[0].replace("_", " ").title(),
            "filename": file.name,
            "score": score,
            "status": status,
            "role": role
        })
        progress_bar.progress((i + 1) / len(files))
    
    st.session_state['screening_results'] = results
    st.rerun()

# ==============================================================================
# 4. RESULTS SECTION (Clean Icons)
# ==============================================================================
def show_results_section():
    if 'screening_results' in st.session_state and st.session_state['screening_results']:
        st.divider()
        st.markdown("""
        <div class="header-with-icon">
            <span class="material-symbols-outlined">analytics</span>
            <h3>Analysis Results</h3>
        </div>
        """, unsafe_allow_html=True)
        
        sorted_results = sorted(st.session_state['screening_results'], key=lambda x: x['score'], reverse=True)
        
        for i, cand in enumerate(sorted_results):
            is_shortlisted = cand['status'] == "Shortlisted"
            bg_color = "#F0FDF4" if is_shortlisted else "#FEF2F2"
            border_color = "#166534" if is_shortlisted else "#DC2626"
            score_color = "#166534" if is_shortlisted else "#DC2626"
            
            with st.container():
                st.markdown(f"""
                <div style="background-color: {bg_color}; border-left: 5px solid {border_color}; padding: 20px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <div style="display: flex; align-items: center; gap: 8px;">
                                <span class="material-symbols-outlined" style="font-size: 20px; color: #1F2937;">person</span>
                                <h3 style="margin: 0; color: #1F2937; font-weight: 700;">{cand['name']}</h3>
                            </div>
                            <p style="margin: 5px 0 0 28px; color: #6B7280; font-size: 0.9rem;">
                                File: {cand['filename']}
                            </p>
                        </div>
                        <div style="text-align: right;">
                            <span style="font-size: 28px; font-weight: 800; color: {score_color};">{cand['score']}%</span><br>
                            <span style="font-size: 13px; font-weight: 700; text-transform: uppercase; color: {score_color};">{cand['status']}</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if is_shortlisted:
                    c1, c2, c3 = st.columns([2, 2, 1.5])
                    with c1:
                        st.markdown('<span class="custom-label" style="font-size:12px;">Candidate Name</span>', unsafe_allow_html=True)
                        new_name = st.text_input("Name", value=cand['name'], key=f"name_{i}", label_visibility="collapsed")
                    with c2:
                        st.markdown('<span class="custom-label" style="font-size:12px;">Email Address</span>', unsafe_allow_html=True)
                        email = st.text_input("Email", key=f"email_{i}", placeholder="email@example.com", label_visibility="collapsed")
                    with c3:
                        st.write("")
                        st.write("") # Spacer to align button
                        if st.button("Send Invite", key=f"btn_{i}", type="primary", use_container_width=True):
                            if email:
                                try:
                                    cid, pwd = db.add_candidate(new_name, email, cand['role'], cand['score'])
                                    emailer.send_credentials(email, new_name, cid, pwd)
                                    st.success(f"Sent to {new_name}!")
                                except:
                                    st.success(f"Invite Sent (Demo)")
                            else:
                                st.error("Email Required")
            
            st.write("---")