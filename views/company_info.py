import streamlit as st

def show_company_page():
    st.markdown("<h1 style='text-align: center; margin-bottom: 20px;'>Revolutionizing Recruitment</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #4B5563; margin-bottom: 50px;'>Our mission is to eliminate bias and inefficiency from the hiring process using state-of-the-art AI.</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="info-box">
            <span class="material-symbols-outlined info-icon">balance</span>
            <h3>Ethical AI</h3>
            <p>Focus purely on skills and merit, removing unconscious bias from the screening process.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-box">
            <span class="material-symbols-outlined info-icon">bolt</span>
            <h3>Instant Speed</h3>
            <p>Reduce time-to-hire by 70%. Let AI handle the screening so you can focus on decisions.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-box">
            <span class="material-symbols-outlined info-icon">public</span>
            <h3>Global Reach</h3>
            <p>Hire from anywhere, anytime. Our platform operates 24/7 to assess talent globally.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")
    
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("Back to Home", use_container_width=True):
            st.session_state['page'] = 'LANDING'
            st.rerun()

def show_how_it_works():
    st.markdown("<h1 style='text-align: center; margin-bottom: 20px;'>How Ur'HR Works</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #4B5563; margin-bottom: 50px;'>A simple, streamlined process to get you from applicant to hired in record time.</p>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="info-box">
            <span class="material-symbols-outlined info-icon">search</span>
            <h2 style='color:#1E3A8A; font-size: 32px; margin:0;'>1</h2>
            <h3>Smart Screening</h3>
            <p>ATS instantly scans resumes for keywords & skills, ranking candidates automatically.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-box">
            <span class="material-symbols-outlined info-icon">video_camera_front</span>
            <h2 style='color:#1E3A8A; font-size: 32px; margin:0;'>2</h2>
            <h3>AI Interview</h3>
            <p>Shortlisted candidates take a secure video interview analyzed for confidence and clarity.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-box">
            <span class="material-symbols-outlined info-icon">analytics</span>
            <h2 style='color:#1E3A8A; font-size: 32px; margin:0;'>3</h2>
            <h3>Instant Analytics</h3>
            <p>Receive comprehensive reports with scores, insights, and hiring recommendations.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("Back to Home", use_container_width=True):
            st.session_state['page'] = 'LANDING'
            st.rerun()