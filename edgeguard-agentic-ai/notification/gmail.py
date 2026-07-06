import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# -----------------------------
# Gmail Configuration
# -----------------------------
SENDER_EMAIL = "abc@gmail.com"
APP_PASSWORD = "pjoz ihdr nqni uhbw"
RECEIVER_EMAIL = "srivijayadharshini17@gmail.com"


def send_email_notification(prediction, health, confidence, remaining_life):

    subject = "🚗 EdgeGuard AI - Vehicle Failure Alert"

    body = f"""
Dear Customer,

EdgeGuard AI has detected a possible vehicle issue.

----------------------------------------
Vehicle Alert
----------------------------------------

Predicted Failure : {prediction}

Vehicle Health : {health}%

AI Confidence : {confidence}%

Remaining Useful Life : {remaining_life}

----------------------------------------

Recommended Action

• Avoid long-distance driving.

• Schedule vehicle maintenance immediately.

• Contact your nearest authorized service center.

Thank you,

EdgeGuard AI
Autonomous Predictive Maintenance Platform
"""

    message = MIMEMultipart()

    message["From"] = SENDER_EMAIL
    message["To"] = RECEIVER_EMAIL
    message["Subject"] = subject

    message.attach(MIMEText(body, "plain"))

    try:

        server = smtplib.SMTP("smtp.gmail.com", 587)

        server.starttls()

        server.login(SENDER_EMAIL, APP_PASSWORD)

        server.sendmail(
            SENDER_EMAIL,
            RECEIVER_EMAIL,
            message.as_string()
        )

        server.quit()

        print("✅ Email Notification Sent Successfully")

    except Exception as e:

        print("❌ Failed to send email")

        print(e)