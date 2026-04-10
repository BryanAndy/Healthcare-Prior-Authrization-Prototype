# 🏥 Healthcare Prior Authorization System (AI + Rules Engine)

## 📌 Overview
This project is a full-stack **mock healthcare prior authorization system** that demonstrates how **AI-assisted decision-making** can be combined with **rules-based automation** to streamline insurance approval workflows.

It simulates how providers submit authorization requests, how systems evaluate them using deterministic rules and machine learning, and how decisions are reviewed and finalized.

---

## 🚀 Key Features

- Submit prior authorization requests via REST API or UI  
- Rules-based engine for deterministic decision logic  
- AI model (scikit-learn) to predict approval likelihood  
- Real-time request status retrieval  
- Approve / Deny workflow for reviewers  
- Dashboard displaying all requests with statuses  
- Logging and error handling for production-like reliability  

---

## 🧠 System Architecture
Frontend (React)
↓
Flask API (Backend)
↓
| Rules Engine | AI Model |

    ↓

PostgreSQL Database (SQLAlchemy ORM)

---

## 🛠️ Tech Stack

### Backend
- Python (Flask)
- SQLAlchemy (ORM)
- PostgreSQL
- scikit-learn (AI model)

### Frontend
- React
- Axios

### Other
- Custom Rules Engine (Python-based)
- RESTful API design

---

## ⚙️ How It Works

1. Provider submits a request (age, procedure, diagnosis, etc.)
2. Rules engine evaluates deterministic conditions:
   - Procedure eligibility
   - Age constraints
   - Pre-existing conditions
3. AI model predicts approval probability
4. Request is stored in database with:
   - AI score
   - Rule decision
   - Rule explanations
5. Reviewer can:
   - Fetch request
   - Approve or Deny
6. Dashboard displays all requests with status and metadata

---

## 📂 Project Structure

healthcare-pa-prototype/
│
├── backend/
│ ├── app.py
│ ├── models.py
│ ├── database.py
│ ├── ai_model.py
│ ├── rules.py
│ └── routes/
│ └── request_routes.py
│
├── frontend/
│ ├── src/
│ │ ├── App.js
│ │ ├── api.js
│ │ └── components/
│ │ ├── SubmitForm.js
│ │ ├── ReviewPanel.js
│ │ └── RequestTable.js
│
└── README.md

---

## 🧪 API Endpoints

### Submit Request

POST /submit_request


**Body:**
```json
{
  "age": 45,
  "procedure_code": 101,
  "diagnosis_code": "D123",
  "pre_existing": false
}

Review Request

GET /review_request/<id>

Make Decision

POST /decision/<id>

Body:

{
  "decision": "APPROVE"
}

Get All Requests

GET /all_requests

🧠 AI Model
Built using RandomForestClassifier
Predicts approval likelihood based on:
Age
Procedure code
Pre-existing conditions
Returns probability score (0–1)
⚖️ Rules Engine

Custom Python-based rules engine that evaluates:

Age restrictions
Procedure eligibility
Pre-existing conditions

Outputs:

Decision (APPROVE / DENY / REVIEW)
Explanation for transparency
🗄️ Database Design

Implemented using SQLAlchemy ORM.

Table: pa_requests

| Column         | Description       |
| -------------- | ----------------- |
| id             | Primary key       |
| diagnosis_code | Diagnosis         |
| procedure_code | Procedure         |
| status         | Decision status   |
| ai_score       | AI prediction     |
| rule_reasons   | Rule explanations |
| submitted_at   | Timestamp         |
| reviewed_at    | Timestamp         |

⚙️ Setup Instructions
1. Clone the repo

git clone <your-repo-url>
cd healthcare-pa-prototype

2. Backend Setup

cd backend
python -m venv venv
venv\Scripts\activate  # Windows

pip install flask sqlalchemy psycopg2-binary scikit-learn flask-cors
python app.py

3. Frontend Setup

cd frontend
npm install
npm start

🧪 Testing
Use Postman or UI to:
Submit requests
Retrieve request status
Approve / Deny
Verify dashboard updates in real-time
🧠 Key Learnings
Built full-stack system integrating AI + rules-based logic
Implemented ORM models and database schema design
Solved real-world issues:
JSON serialization (datetime)
NumPy → Python type conversion
Schema mismatch between ORM and DB
Designed production-like API workflows

🚀 Future Improvements
Add authentication (provider login)
Implement AI explainability (feature importance)
Use Alembic for DB migrations
Deploy using Docker + cloud (AWS/GCP)
Improve UI with modern dashboard styling

📄 License

MIT License