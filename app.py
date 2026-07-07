from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    incoming_message = request.form.get("Body", "")
    sender = request.form.get("From", "")
    print(f"New message from {sender}: {incoming_message}")

    # Build a reply
    response = MessagingResponse()
    response.message(f"Thanks for your message! You said: {incoming_message}")

    return str(response), 200, {"Content-Type": "application/xml"}

@app.route("/", methods=["GET"])
def home():
    return "Bot is running!", 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)