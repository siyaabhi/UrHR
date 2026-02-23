# modules/ats_engine.py
import PyPDF2
import io

def extract_text_from_pdf(uploaded_file):
    """
    Helper to read PDF file content.
    Input: The uploaded_file object from Streamlit.
    Output: A single string containing all text from the PDF.
    """
    try:
        # Create a PDF reader object
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        
        # Loop through all pages and extract text
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
            
        return text.lower() # Return lowercase for easier matching
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

def calculate_ats_score(text, job_description):
    """
    Simple logic: Checks how many words from JD are in the Resume.
    Returns a score between 0 and 100.
    """
    if not text:
        return 0
    
    # Clean up the Job Description (remove small words)
    jd_words = set(word.lower() for word in job_description.split() if len(word) > 4)
    
    # Clean up the Resume text
    resume_words = set(text.split())
    
    if len(jd_words) == 0:
        return 0
    
    # Find matching words
    matched_words = jd_words.intersection(resume_words)
    
    # Calculate percentage match
    score = (len(matched_words) / len(jd_words)) * 100
    
    # Boost the score slightly (to make the demo more realistic)
    final_score = min(100, int(score + 20)) 
    
    return final_score