import streamlit as st

def show_help_center():
    st.write(""); st.write("")

    st.markdown("""
    <div style="text-align: center; margin-bottom: 30px;">
        <h1 style="font-size: 3rem; margin-bottom: 10px;">How can we help?</h1>
    </div>
    """, unsafe_allow_html=True)
    
    c_side1, c_search, c_side2 = st.columns([1, 2, 1])
    with c_search:
        search_query = st.text_input("", placeholder="🔍 Search for answers...", label_visibility="collapsed")
    
    st.write(""); st.write("")

    c_faq, c_contact = st.columns([2, 1], gap="large")
    
    with c_faq:
        st.markdown("### Common Questions")
        faq_data = [
            {"q": "How do I reset my candidate password?", "a": "Candidates can reset their password by contacting the HR admin directly. Admin can regenerate credentials from the Dashboard."},
            {"q": "Is the video interview recorded?", "a": "Yes, video responses are securely recorded and analyzed for sentiment and confidence scores."},
            {"q": "How does the ATS scoring work?", "a": "Our ATS engine compares resume keywords against the Job Description (JD) using NLP matching to generate a percentage score."},
            {"q": "My camera is not working during the exam.", "a": "Please ensure you have allowed browser permissions for Camera/Microphone. Refresh the page and try again."},
            {"q": "Can I retake the interview?", "a": "Currently, interviews are one-time only unless the recruiter manually resets your status."}
        ]
        
        filtered_faq = [item for item in faq_data if search_query.lower() in item['q'].lower() or search_query.lower() in item['a'].lower()]
        
        if filtered_faq:
            for item in filtered_faq:
                with st.expander(item['q']):
                    st.write(item['a'])
        else:
            st.info("No results found matching your query.")

    with c_contact:
        st.markdown("""
        <div class="contact-card">
            <h3 style="margin-bottom: 10px;">Still need help?</h3>
            <p style="color: #4B5563; margin-bottom: 25px; font-size:0.95rem;">Our support team is available 24/7 to assist you with any technical issues.</p>
            <div style="background: #FFFFFF; padding: 20px; border-radius: 12px; border: 1px solid #E5E7EB;">
                <p style="font-size: 0.9rem; color: #4B5563; margin-bottom: 5px;">Email Support</p>
                <p style="font-weight: 700; color: #1E3A8A; font-size: 1.1rem; margin:0;">urhr.recruitment@gmail.com</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write(""); st.write(""); st.write("")
    col_center = st.columns([1, 1, 1])
    with col_center[1]:
        if st.button("Back to Home", use_container_width=True): st.session_state['page'] = 'LANDING'; st.rerun()