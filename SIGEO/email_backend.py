import os
import requests
from django.core.mail.backends.base import BaseEmailBackend


class BrevoEmailBackend(BaseEmailBackend):
    def send_messages(self, email_messages):
        api_key = os.getenv('BREVO_API_KEY')
        if not api_key:
            return 0

        url = "https://api.brevo.com/v3/smtp/email"
        headers = {
            "accept": "application/json",
            "api-key": api_key,
            "content-type": "application/json",
        }

        num_sent = 0
        for message in email_messages:
            from_email = message.from_email or os.getenv('EMAIL_HOST_USER')
            sender_name = "SIGEO IFPR"

            if "<" in from_email and ">":
                sender_name = from_email.split("<")[0].strip()
                from_email = from_email.split("<")[1].split(">")[0].strip()

            html_content = None
            if hasattr(message, 'alternatives'):
                for content, mimetype in message.alternatives:
                    if mimetype == 'text/html':
                        html_content = content
                        break

            payload = {
                "sender": {"name": sender_name, "email": from_email},
                "to": [{"email": addr} for addr in message.to],
                "subject": message.subject,
            }

            if html_content:
                payload["htmlContent"] = html_content
            else:
                payload["textContent"] = message.body

            try:
                response = requests.post(url, json=payload, headers=headers, timeout=10)
                if response.status_code in (200, 201, 202):
                    num_sent += 1
                elif not self.fail_silently:
                    raise Exception(f"Erro Brevo ({response.status_code}): {response.text}")
            except Exception as e:
                if not self.fail_silently:
                    raise e

        return num_sent