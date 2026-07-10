# AI-First CRM HCP Module

AI-powered Healthcare Professional (HCP) Customer Relationship Management (CRM) system built using React, Redux, FastAPI, PostgreSQL, Groq LLM, and LangGraph-inspired AI workflow.

This application enables pharmaceutical and life science field representatives to log HCP interactions through a conversational AI assistant instead of manually filling forms.

---

## Features

### AI-Powered Interaction Logging
Users can describe interactions in natural language.

Example:

```text
Today I met Dr Smith.

Discussed Product X efficacy.

Shared brochure and sample kit.

Doctor sentiment was positive.
```

The AI automatically extracts and fills:

- HCP Name
- Interaction Type
- Date
- Time
- Attendees
- Topics Discussed
- Materials Shared
- Samples Distributed
- Sentiment
- Outcomes
- Follow-Up Actions

---

## Implemented AI Tools

### Tool 1 – Log Interaction

Logs interaction details from conversational input.

Example:

```text
Today I met Dr Smith and discussed Product X.
```

Automatically fills the CRM form.

---

### Tool 2 – Edit Interaction

Updates only modified fields while preserving existing information.

Example:

```text
Change sentiment to Negative.
```

Updates only sentiment.

---

### Tool 3 – Generate Follow-Ups

Generates recommended follow-up actions.

Example:

```text
Generate follow up actions.
```

Output:

```text
1. Schedule follow-up visit
2. Share Product Brochure
3. Send Clinical Study PDF
```

---

### Tool 4 – Summarize Interaction

Creates concise summaries of interactions.

Example:

```text
Summarize interaction.
```

---

### Tool 5 – Recommend Materials

Suggests relevant materials to share with HCPs.

Example:

```text
Recommend materials.
```

Output:

```text
Product Brochure
Clinical Study PDF
Dosage Guide
```

---

## Voice Input Support

The AI assistant supports speech-to-text logging using browser speech recognition.

Users can:

- Click the microphone icon
- Speak naturally
- Automatically populate the message box
- Submit interaction

---

## Tech Stack

### Frontend

- React
- Redux Toolkit
- Axios
- Vite

### Backend

- FastAPI
- Python

### Database

- PostgreSQL
- SQLAlchemy

### AI Layer

- Groq API
- Llama-3.3-70B-Versatile
- LangGraph-based workflow design

---

## Project Structure

```text
ai-first-crm/

├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── redux/
│   │   ├── api/
│   │   └── App.jsx
│   │
│   └── package.json
│
├── backend/
│   ├── api/
│   ├── db/
│   ├── llm/
│   ├── utils/
│   ├── main.py
│   └── requirements.txt
│
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-first-crm.git
```

```bash
cd ai-first-crm
```

---

## Backend Setup

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create:

```text
.env
```

Add:

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Run backend:

```bash
uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

---

## Frontend Setup

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run:

```bash
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

## Sample Test Cases

### Log Interaction

```text
Today I met Dr Smith.

Discussed Product X efficacy.

Shared brochure and sample kit.

Doctor sentiment was Positive.
```

---

### Edit Interaction

```text
Change sentiment to Negative.
```

---

### Generate Follow-Ups

```text
Generate follow up actions.
```

---

### Summarize Interaction

```text
Summarize interaction.
```

---

### Recommend Materials

```text
Recommend materials.
```

---

## Assignment Objective

Build an AI-first CRM HCP module where users interact through a conversational assistant instead of manually filling forms.

The assistant extracts structured CRM data and automatically updates the interaction form.

---

## Author

Mahesh Gayakwad

BCA Graduate – 2026

AI-First CRM HCP Module Assignment