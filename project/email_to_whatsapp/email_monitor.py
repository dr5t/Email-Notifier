import imaplib
import email
from email.header import decode_header
import os
import time

class EmailMonitor:
    def __init__(self, email_user, email_pass, imap_server='imap.gmail.com'):
        self.email_user = email_user
        self.email_pass = email_pass
        self.imap_server = imap_server
        self.mail = None

    def connect(self):
        try:
            self.mail = imaplib.IMAP4_SSL(self.imap_server)
            self.mail.login(self.email_user, self.email_pass)
            print("Connected to email server.")
        except Exception as e:
            print(f"Connection failed: {e}")
            self.mail = None

    def check_for_emails(self):
        if not self.mail:
            self.connect()
            if not self.mail:
                return []

        try:
            self.mail.select("inbox")
            status, messages = self.mail.search(None, 'UNSEEN')
            
            email_ids = messages[0].split()
            new_emails = []

            for e_id in email_ids:
                status, msg_data = self.mail.fetch(e_id, "(RFC822)")
                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])
                        subject, encoding = decode_header(msg["Subject"])[0]
                        if isinstance(subject, bytes):
                            subject = subject.decode(encoding if encoding else "utf-8")
                        
                        sender = msg.get("From")
                        body = self.get_email_body(msg)
                        
                        new_emails.append({
                            "sender": sender,
                            "subject": subject,
                            "body": body
                        })
            return new_emails

        except Exception as e:
            print(f"Error checking emails: {e}")
            self.mail = None 
            return []

    def get_email_body(self, msg):
        body = ""
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition"))

                if "attachment" not in content_disposition:
                    if content_type == "text/plain":
                         payload = part.get_payload(decode=True)
                         if payload:
                             charset = part.get_content_charset() or 'utf-8'
                             try:
                                 body = payload.decode(charset, errors='replace')
                             except:
                                 body = payload.decode('utf-8', errors='replace')
                             break
        else:
            payload = msg.get_payload(decode=True)
            if payload:
                charset = msg.get_content_charset() or 'utf-8'
                try:
                    body = payload.decode(charset, errors='replace')
                except:
                    body = payload.decode('utf-8', errors='replace')
        return body
