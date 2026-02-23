# modules/email_sender.py
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# --- CONFIGURATION ---
# Replace with your actual email and the App Password you generated
SENDER_EMAIL = "urhr.recruitment@gmail.com"
SENDER_PASSWORD = "apax aorx ddqm nker"  # Paste the 16-digit App Password here

def send_credentials(candidate_email, candidate_name, uid, password):
    """
    Sends an email to the candidate with their login details.
    """
    if not candidate_email:
        return False, "No email provided."

    try:
        # Create the email content
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = candidate_email
        msg["Subject"] = "Ur'HR Interview Invitation - Login Credentials"

        body = f"""
        Hello {candidate_name},

        Congratulations! You have been shortlisted for the interview.
        
        Here are your login details for the Ur'HR Portal:
        ------------------------------------------------
        User ID  : {uid}
        Password : {password}
        ------------------------------------------------

        Please login to the portal to start your AI Interview.

        Best Regards,
        Ur'HR Recruitment Team
        """
        msg.attach(MIMEText(body, "plain"))

        # Connect to Gmail Server
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, candidate_email, msg.as_string())

        return True, "Email sent successfully!"
    
    except Exception as e:
        return False, f"Failed to send email: {e}"