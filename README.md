\# 🔔 Notification Prioritization Engine



An AI-driven Notification Prioritization System built using FastAPI and Machine Learning.



This system intelligently decides whether a notification should be:



\- ✅ Sent \*\*Now\*\*

\- ⏳ Scheduled for \*\*Later\*\*

\- ❌ Suppressed (\*\*Never\*\*)



---



\## 🚀 Problem Statement



Modern applications send notifications from multiple services such as messages, promotions, reminders, alerts, and system events.



Users often experience:



\- Notification overload

\- Repetitive alerts

\- Low-value notifications

\- Important alerts getting delayed

\- Alert fatigue



This system solves that by intelligently prioritizing notifications in real time.



---



\## 🧠 Solution Overview



The system follows a layered decision pipeline:



1\. Expiry Check

2\. Exact Duplicate Detection

3\. Near-Duplicate Detection (NLP based)

4\. Urgent Event Rule

5\. Quiet Hour Rule

6\. Alert Fatigue Control

7\. Machine Learning Engagement Prediction

8\. Final Classification (Now / Later / Never)

9\. Fallback Mechanism

10\. Audit Logging



---



\## 🏗️ Architecture Flow



Incoming Notification  

↓  

Rule-Based Filters  

↓  

Fatigue Control  

↓  

ML Engagement Prediction  

↓  

Decision Engine  

↓  

API Response  



---



\## 🤖 Machine Learning Model



\- Model: RandomForestClassifier

\- Features Used:

&nbsp; - event\_type

&nbsp; - priority\_hint

&nbsp; - hour

&nbsp; - channel

&nbsp; - notifications\_last\_hour

\- Output:

&nbsp; - Probability of user engagement



Decision thresholds:

\- > 0.7 → NOW

\- 0.4–0.7 → LATER

\- < 0.4 → NEVER



---



\## 🌐 API Endpoint



\### POST `/notify`



\### Request Body:



```json

{

&nbsp; "user\_id": 15,

&nbsp; "event\_type": "promotion",

&nbsp; "priority\_hint": 3,

&nbsp; "hour": 23,

&nbsp; "notifications\_last\_hour": 2,

&nbsp; "message": "50% OFF sale today!"

}

Response:

JSON

Copy code

{

&nbsp; "decision": "Later",

&nbsp; "reason": "Promotion during quiet hours"

}

⚙️ How To Run Locally

1️⃣ Install Dependencies

Bash

Copy code

pip install -r requirements.txt

2️⃣ Run FastAPI Server

Bash

Copy code

uvicorn main:app --reload

3️⃣ Open Swagger UI

Copy code



http://127.0.0.1:8000/docs

🛡️ Key Features

Rule-based filtering

Exact duplicate prevention

Near duplicate detection (semantic similarity)

Alert fatigue protection

Configurable business rules

ML-based engagement prediction

Fallback mechanism

Explainable decisions

REST API integration

🔮 Future Improvements

Reinforcement Learning for long-term optimization

Vector database for scalable duplicate detection

User personalization scoring

Deployment on cloud (AWS / Render)

Real-time event streaming (Kafka)

