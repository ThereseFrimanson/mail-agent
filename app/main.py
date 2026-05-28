from fastapi import FastAPI

from services.mock_emails import mock_emails
from services.ai_service import analyze_email
from services.reply_service import generate_reply

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Mail agent is running"}


@app.get("/emails")
def get_emails():

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3,
        "Unknown": 4,
    }

    analyzed_emails = []

    for email in mock_emails:

        analysis = analyze_email(email)

        reply = generate_reply(email, analysis)

        analyzed_emails.append({
            "sender": email["sender"],
            "subject": email["subject"],
            "analysis": analysis,
            "suggested_reply": reply,
        })

    analyzed_emails.sort(
        key=lambda email: priority_order.get(
            email["analysis"].get("priority", "Unknown"),
            4
        )
    )

    return analyzed_emails