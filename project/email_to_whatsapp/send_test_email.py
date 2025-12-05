import smtplib
import os
from dotenv import load_dotenv
from email.mime.text import MIMEText

load_dotenv()

def send_test_email():
    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")
    
    if not sender or not password:
        print("Credentials not found in .env")
        return

    msg = MIMEText("This is a test email to verify the WhatsApp notification system.")
    msg['Subject'] = "Antigravity Verification Test"
    msg['From'] = sender
    msg['To'] = sender

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender, password)
            server.send_message(msg)
        print("Test email sent successfully!")
    except Exception as e:
        print(f"Failed to send test email: {e}")

if __name__ == "__main__":
    send_test_email()
