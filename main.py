import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import schedule
import time
import os
from dotenv import load_dotenv

# Load secrets from .env
load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
API_KEY = os.getenv("API_KEY")
CITY = os.getenv("CITY")
EMAIL_TO = os.getenv("EMAIL_TO")

# --- WEATHER FUNCTION ---
def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        return f"Error: {data.get('message')}"

    weather = data["weather"][0]["description"].title()
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]

    report = (
        f"🌤️ Weather Report for {city}\n"
        f"- Condition: {weather}\n"
        f"- Temperature: {temp}°C (feels like {feels_like}°C)\n"
        f"- Humidity: {humidity}%"
    )
    return report

# --- EMAIL FUNCTION ---
def send_email(report):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO
    msg["Subject"] = f"Daily Weather Report - {CITY}"

    msg.attach(MIMEText(report, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, EMAIL_TO, msg.as_string())
        server.quit()
        print("✅ Email sent successfully!")
    except Exception as e:
        print("❌ Error sending email:", e)

# --- MAIN TASK ---
def job():
    report = get_weather(CITY)
    print(report)  # For debugging
    send_email(report)

# Run once for testing
if __name__ == "__main__":
    job()

    # (Optional) Schedule every day at 09:00
    # schedule.every().day.at("09:00").do(job)
    # while True:
    #     schedule.run_pending()
    #     time.sleep(60)
