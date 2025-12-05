from twilio.rest import Client

class WhatsAppSender:
    def __init__(self, sid, token, from_number):
        self.client = Client(sid, token)
        self.from_number = from_number

    def send_notification(self, to_number, email_data):
        try:
            body = (
                f"📧 *New Email*\n\n"
                f"*From:* {email_data['sender']}\n"
                f"*Subject:* {email_data['subject']}\n\n"
                f"{email_data['body'][:1000]}..." 
            )
            
            # Ensure number has whatsapp: prefix for Twilio
            if not to_number.startswith("whatsapp:"):
                to_number = f"whatsapp:{to_number}"

            message = self.client.messages.create(
                body=body,
                from_=self.from_number,
                to=to_number
            )
            print(f"Message sent to {to_number}: {message.sid}")
            return True
        except Exception as e:
            print(f"Failed to send WhatsApp message: {e}")
            return False

    def send_message(self, to_number, text_body):
        try:
            if not to_number.startswith("whatsapp:"):
                to_number = f"whatsapp:{to_number}"

            message = self.client.messages.create(
                body=text_body,
                from_=self.from_number,
                to=to_number
            )
            print(f"Simple message sent to {to_number}: {message.sid}")
            return True
        except Exception as e:
            print(f"Failed to send WhatsApp simple message: {e}")
            return False
