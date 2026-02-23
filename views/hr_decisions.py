import streamlit as st
import os
import time

# --- IMPORT MODULES ---
try:
    import modules.db_manager as db
    import modules.report_generator as report_gen
except ImportError:
    pass

# ==============================================================================
# 1. MODULAR CSS
# ==============================================================================
# ==============================================================================
# 1. MODULAR CSS (UPDATED WITH FIXES)
# ==============================================================================
def inject_decisions_css():
    st.markdown("""
    <style>
        /* METRIC BOXES */
        [data-testid="stMetric"] {
            background-color: #FFFFFF !important;
            border: 1px solid #E5E7EB !important;
            padding: 15px !important;
            border-radius: 12px !important;
            box-shadow: 0 2px 5px rgba(0,0,0,0.05) !important;
        }
        [data-testid="stMetricValue"] { color: #1E3A8A !important; font-size: 28px !important; font-weight: 800 !important; }

        /* GENERAL BUTTONS */
        div.stButton > button {
            border-radius: 8px !important;
            font-weight: 700 !important;
            padding: 0.5rem 1rem !important;
            border: none !important;
            width: 100%;
        }

        /* --- FIX 1: EXPANDER STYLING (Removes Black Shadow) --- */
        [data-testid="stExpander"] {
            background-color: #FFFFFF !important;
            border: 1px solid #E5E7EB !important;
            border-radius: 8px !important;
            box-shadow: none !important;
        }
        
        /* This specific rule forces the inside of the box to be White, not Black */
        [data-testid="stExpanderDetails"] {
            background-color: #FFFFFF !important;
            color: #1F2937 !important;
            border-top: 1px solid #E5E7EB;
        }

        /* The Header Area */
        [data-testid="stExpander"] summary {
            background-color: #F8FAFC !important;
            color: #1E3A8A !important;
            font-weight: 700 !important;
            border-radius: 8px !important;
        }
        [data-testid="stExpander"] summary:hover {
            color: #1E3A8A !important;
            background-color: #EFF6FF !important;
        }
        [data-testid="stExpander"] summary svg {
            fill: #1E3A8A !important;
        }
        
        /* --- FIX 2: DOWNLOAD BUTTON (Forces Blue) --- */
        [data-testid="stDownloadButton"] button {
            background-color: #1E3A8A !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 8px !important;
            font-weight: 700 !important;
            width: 100% !important;
        }
        [data-testid="stDownloadButton"] button:hover {
            background-color: #172554 !important;
            color: #FFFFFF !important;
        }
        [data-testid="stDownloadButton"] p {
             color: #FFFFFF !important;
        }

        /* DETAILED METRIC CARD */
        .metric-card-inner {
            background-color: #FFFFFF;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            border: 1px solid #E5E7EB;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        }
        .metric-card-inner h4 { margin: 0; color: #6B7280; font-size: 13px; font-weight: 600; text-transform: uppercase; }
        .metric-card-inner p { margin: 5px 0 0 0; color: #1F2937; font-size: 24px; font-weight: 800; }

        /* HEADERS */
        .header-with-icon { display: flex; align-items: center; gap: 12px; margin-bottom: 20px; }
        .header-with-icon span { font-size: 32px; color: #1E3A8A; }
        .header-with-icon h2, .header-with-icon h3 { margin: 0; color: #1E3A8A; font-weight: 900; }
    </style>
    """, unsafe_allow_html=True)
# ==============================================================================
# 2. MAIN DECISIONS MODULE
# ==============================================================================
def show_decisions_module():
    inject_decisions_css()
    
    st.markdown("""
    <div class="header-with-icon">
        <span class="material-symbols-outlined">handshake</span>
        <h2>Hiring Decisions</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # --- FETCH DATA ---
    real_candidates = []
    try:
        all_data = db.fetch_all_candidates()
        if all_data:
             real_candidates = [c for c in all_data if c.get('status') == 'Completed']
    except Exception as e:
        st.error(f"Database Error: {e}")
        return

    if not real_candidates:
        st.info("No candidates have completed the interview process yet.")
        return
    
    # --- METRICS ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Pipeline", len(all_data) if 'all_data' in locals() else 0)
    col2.metric("Interviews Done", len(real_candidates))
    col3.metric("Pending Action", (len(all_data) if 'all_data' in locals() else 0) - len(real_candidates))
    
    st.divider()
    
    st.markdown("""
    <div class="header-with-icon">
        <span class="material-symbols-outlined">trophy</span>
        <h3>Final Candidate List</h3>
    </div>
    """, unsafe_allow_html=True)
    
    for i, row in enumerate(real_candidates):
        name = row.get('name', 'Unknown')
        safe_name = name.replace(" ", "_")
        score_val = row.get('final_score', 0)
        email = row.get('email', '')
        
        # Color Logic
        try: score_num = float(score_val)
        except: score_num = 0
        score_color = "#166534" if score_num > 80 else "#CA8A04"
        
        # --- CANDIDATE MAIN CARD ---
        with st.container():
            st.markdown(f"""
            <div style="background-color: #FFFFFF; border: 1px solid #E5E7EB; padding: 20px; border-radius: 12px; margin-bottom: 5px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <div style="display: flex; align-items: center; gap: 10px;">
                        <span class="material-symbols-outlined" style="color: #1E3A8A; font-size: 28px;">account_circle</span>
                        <h3 style="margin: 0; color: #1F2937; font-size: 20px;">{name}</h3>
                    </div>
                    <p style="margin: 5px 0 0 38px; color: #6B7280; font-size: 0.9rem;">
                        <strong>Role:</strong> {row.get('job_role', 'N/A')} <br>
                        <strong>Email:</strong> {email}
                    </p>
                </div>
                <div style="text-align: right;">
                    <span style="font-size: 14px; color: #6B7280; font-weight: 600;">FINAL SCORE</span><br>
                    <span style="font-size: 32px; font-weight: 900; color: {score_color};">{score_val}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # --- EXPANDABLE REPORT SECTION (The "Arrow Button") ---
            with st.expander(f"View Detailed Report for {name}"):
                
                # 1. The 4 Metric Boxes (Like your Screenshot)
                try:
                    eye_loss = int(row.get('score_eye_tracking', 0))
                    eye_contact = 100 - eye_loss
                except: eye_contact = 0
                
                m1, m2, m3, m4 = st.columns(4)
                with m1:
                    st.markdown(f"""<div class="metric-card-inner"><h4>Confidence</h4><p>{row.get('score_confidence', 0)}%</p></div>""", unsafe_allow_html=True)
                with m2:
                    st.markdown(f"""<div class="metric-card-inner"><h4>Nervousness</h4><p>{row.get('score_nervousness', 0)}%</p></div>""", unsafe_allow_html=True)
                with m3:
                    st.markdown(f"""<div class="metric-card-inner"><h4>Eye Contact</h4><p>{eye_contact}%</p></div>""", unsafe_allow_html=True)
                with m4:
                    st.markdown(f"""<div class="metric-card-inner"><h4>Answers</h4><p>{row.get('score_answers', 0)}/100</p></div>""", unsafe_allow_html=True)
                
                st.write("") # Spacer

                # 2. Action Buttons (Delete & Download)
                b1, b2 = st.columns([1, 1])
                
                with b1:
                    # DELETE BUTTON
                    if st.button("🗑️ Delete Candidate", key=f"del_{i}", type="primary"):
                        try:
                            db.delete_candidate(email)
                            st.success("Deleted!")
                            time.sleep(0.5)
                            st.rerun()
                        except Exception as e: st.error(f"Failed: {e}")
                
                with b2:
                    # DOWNLOAD PDF BUTTON
                    report_path = f"reports/Report_{safe_name}.pdf"
                    if not os.path.exists(report_path):
                        try: report_path = report_gen.generate_candidate_report(row)
                        except: report_path = None
                    
                    if report_path and os.path.exists(report_path):
                        with open(report_path, "rb") as pdf:
                            st.download_button(
                                label="📄 Download PDF Report",
                                data=pdf,
                                file_name=f"Report_{safe_name}.pdf",
                                mime="application/pdf",
                                key=f"dl_{i}",
                                use_container_width=True
                            )
                    else:
                        st.button("⚠️ Report Unavailable", disabled=True, key=f"no_{i}")
            
            st.write("") # Spacer between candidates