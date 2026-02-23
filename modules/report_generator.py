from fpdf import FPDF
import os

if not os.path.exists("reports"):
    os.makedirs("reports")

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, "Ur'HR - Candidate Interview Report", 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_candidate_report(candidate):
    """
    Generates a PDF report for a single candidate using Dictionary data.
    """
    pdf = PDF()
    pdf.add_page()
    
    # Extract data safely
    c_name = candidate.get('name', 'Unknown')
    c_role = candidate.get('job_role', 'N/A')
    c_final = candidate.get('final_score', 0)
    c_email = candidate.get('email', 'N/A')
    c_status = candidate.get('status', 'Completed')

    # 1. Candidate Info
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, f"Candidate Name: {c_name}", ln=True)
    pdf.cell(0, 10, f"Job Role: {c_role}", ln=True)
    pdf.cell(0, 10, f"Email: {c_email}", ln=True)
    pdf.cell(0, 10, f"Interview Status: {c_status}", ln=True)
    pdf.ln(10)
    
    # 2. Final Score
    pdf.set_font("Arial", 'B', 16)
    pdf.set_fill_color(220, 230, 255) 
    pdf.cell(0, 15, f"Final Performance Score: {c_final}/100", ln=True, fill=True, align='C')
    pdf.ln(10)
    
    # 3. Detailed Metrics
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Detailed AI Analysis:", ln=True)
    
    pdf.set_font("Arial", size=12)
    
    # Calculate Eye Contact
    try:
        eye_loss = int(candidate.get('score_eye_tracking', 0))
        eye_contact = 100 - eye_loss
    except:
        eye_contact = 0

    metrics = [
        ("Confidence Score", f"{candidate.get('score_confidence', 0)}%"),
        ("Nervousness Level", f"{candidate.get('score_nervousness', 0)}%"),
        ("Focus / Eye Contact", f"{eye_contact}%"),
        ("Answer Quality", f"{candidate.get('score_answers', 0)}/100"),
        ("ATS Score", f"{candidate.get('ats_score', 0)}%")
    ]
    
    for label, value in metrics:
        pdf.cell(140, 10, label, border=1)
        pdf.cell(50, 10, value, border=1, ln=True, align='C')

    # 4. Recommendation
    pdf.ln(10)
    pdf.set_font("Arial", 'I', 11)
    
    try: final_val = float(c_final)
    except: final_val = 0

    if final_val >= 80: verdict = "Highly Recommended."
    elif final_val >= 50: verdict = "Recommended for review."
    else: verdict = "Not Recommended."
        
    pdf.multi_cell(0, 10, f"AI Recommendation: {verdict}")
    
    safe_name = c_name.replace(' ', '_')
    filename = f"reports/Report_{safe_name}.pdf"
    pdf.output(filename)
    return filename