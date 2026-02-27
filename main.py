from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

# -----------------------------
# Request Model
# -----------------------------
class Notification(BaseModel):
    user_id: int
    event_type: str
    priority_hint: int
    hour: int
    notifications_last_hour: int
    message: str


# -----------------------------
# Decision Logic (Simplified)
# -----------------------------
def decide_notification(event: Notification):

    # 1. Urgent rule
    if event.event_type == "security_alert":
        return "Now", "Urgent security alert"

    # 2. Quiet hour rule
    if event.event_type == "promotion" and event.hour >= 22:
        return "Later", "Promotion during quiet hours"

    # 3. Fatigue rule
    if event.notifications_last_hour >= 5:
        return "Later", "User fatigue detected"

    # 4. Simple ML-like probability simulation
    open_prob = random.random()

    if open_prob > 0.7:
        return "Now", f"High engagement probability {round(open_prob,2)}"
    elif open_prob > 0.4:
        return "Later", f"Moderate engagement probability {round(open_prob,2)}"
    else:
        return "Never", f"Low engagement probability {round(open_prob,2)}"


# -----------------------------
# API Endpoint
# -----------------------------
@app.post("/notify")
def process_notification(notification: Notification):

    decision, reason = decide_notification(notification)

    return {
        "decision": decision,
        "reason": reason
    }