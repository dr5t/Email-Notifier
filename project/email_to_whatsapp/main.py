import os
import time
from dotenv import load_dotenv
from email_monitor import EmailMonitor
from whatsapp_sender import WhatsAppSender

# Load credentials
load_dotenv()

# Configuration
EMAIL_USER = os.getenv("EMAIL_ADDRESS")
EMAIL_PASS = os.getenv("EMAIL_PASSWORD")
IMAP_SERVER = os.getenv("IMAP_SERVER", "imap.gmail.com")

TWILIO_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_FROM = os.getenv("TWILIO_WHATSAPP_NUMBER")
TWILIO_TO = os.getenv("TARGET_WHATSAPP_NUMBER")

def main():
    print("Starting Email to WhatsApp Notifier (Twilio API Mode)...")
    
    # Initialize Twilio Sender
    sender = WhatsAppSender(TWILIO_SID, TWILIO_TOKEN, TWILIO_FROM)
    monitor = EmailMonitor(EMAIL_USER, EMAIL_PASS, IMAP_SERVER)
    
    monitor.connect()
    
    while True:
        try:
            print("Checking for new emails...")
            new_emails = monitor.check_for_emails()
            
            if new_emails:
                print(f"Found {len(new_emails)} new emails.")
               
                for email_data in new_emails:
                     sender.send_notification(TARGET_NUMBER, email_data)
                     time.sleep(20) 
            
            time.sleep(60)
            
        except KeyboardInterrupt:
            print("Stopping...")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
