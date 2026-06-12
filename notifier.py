"""
Notification module for sending research paper reports via email.
"""
import smtplib
from email.mime.text import MIMEText

from config import EMAIL_SENDER, EMAIL_RECEIVER, EMAIL_PASSWORD

def send_email(report):
    """
    Send a research paper digest report via email using SMTP.
    
    Args:
        report (str): The formatted report content to send.
    """

    sender = EMAIL_SENDER
    receiver = EMAIL_RECEIVER
    password = EMAIL_PASSWORD

    # create UTF-8 email
    msg = MIMEText(report, "plain", "utf-8")
    msg["Subject"] = "Research Paper Alert"
    msg["From"] = sender
    msg["To"] = receiver

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(sender, password)

    server.sendmail(sender, receiver, msg.as_string())

    server.quit()