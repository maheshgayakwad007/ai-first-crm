# 🌟 AI-First CRM: HCP Interaction Module

[![React](https://img.shields.io/badge/Frontend-React%20%2B%20Vite-blue?logo=react&logoColor=white)](https://react.dev/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-green?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Groq](https://img.shields.io/badge/AI_Inference-Groq_Cloud-orange?logo=groq&logoColor=white)](https://groq.com/)
[![Llama-3.3](https://img.shields.io/badge/LLM-Llama%203.3%2070B-red)](https://meta.ai/)

An AI-first Healthcare Professional (HCP) Customer Relationship Management (CRM) module. Designed for pharmaceutical and life science field representatives, this application replaces traditional, complex data-entry forms with a conversational AI assistant. Representatives can log meetings, update interactions, and request insights using natural language or voice input.

---

## 📖 Table of Contents
1. [Key Features](#-key-features)
2. [AI Assistant Capabilities (5 Core Tools)](#-ai-assistant-capabilities-5-core-tools)
3. [Architecture Overview](#%EF%B8%8F-architecture-overview)
4. [Tech Stack](#-tech-stack)
5. [Project Structure](#-project-structure)
6. [Getting Started](#-getting-started)
   - [Prerequisites](#prerequisites)
   - [Backend Setup](#backend-setup)
   - [Frontend Setup](#frontend-setup)
7. [Sample Test Cases](#-sample-test-cases)
8. [Author](#-author)

---

## 🚀 Key Features

* **Conversational Logging:** Fill complex CRM forms automatically by describing the interaction in natural English.
* **Smart Update/Editing:** Tell the assistant what to change, and it will update only specific fields while leaving the rest of the form intact.
* **Browser-Native Voice Input:** Log interactions hands-free using integrated speech-to-text recognition.
* **Structured Information Extraction:** Parses names, attendees, sentiment, discussions, outcomes, and materials in real time.
* **LangGraph-Inspired Design:** Modular architecture built to scale with different agent tools.

---

## 🛠️ AI Assistant Capabilities (5 Core Tools)

The assistant uses an intent-routing logic to select the correct tool for the job.

### 📝 Tool 1: Log Interaction
Extracts a complete structured profile from unstructured meeting descriptions.
* **User Input:** *"Today I met Dr Smith at 3 PM. We discussed Product X and shared a brochure. The sentiment was very positive."*
* **AI Action:** Extracts `"Dr Smith"`, `"Face to Face Meeting"`, `"Product X"`, `"Positive"`, `"brochure"` and populates the dashboard.

### ✏️ Tool 2: Edit Interaction
Intelligently updates specific fields of the active interaction based on follow-up user requests.
* **User Input:** *"Change sentiment to Negative"*
* **AI Action:** Updates only the `sentiment` field on the active form while keeping other fields (HCP Name, attendees, etc.) unchanged.

### 📋 Tool 3: Generate Follow-Ups
Recommends relevant follow-up actions to improve post-visit engagement.
* **User Input:** *"Generate follow up actions"*
* **AI Action:** Suggests actionable steps like scheduling a follow-up visit, sending study materials, or planning a demonstration.

### 🔍 Tool 4: Summarize Interaction
Creates a high-level summary of the current interaction history.
* **User Input:** *"Summarize interaction"*
* **AI Action:** Generates a concise summary paragraph highlighting key details and outcomes.

### 📚 Tool 5: Recommend Materials
Suggests contextually relevant clinical papers, brochures, or dosage guides based on the discussion topics.
* **User Input:** *"Recommend materials"*
* **AI Action:** Suggests specific resources (e.g., Product Brochure, Clinical Study PDF, Dosage Guide) to share with the HCP.

---

## 🏗️ Architecture Overview

```mermaid
graph TD
    User([Field Representative]) -->|Natural Language / Voice| Frontend[React + Redux Toolkit]
    Frontend -->|POST JSON /api/chat| Backend[FastAPI Server]
    Backend -->|Router / Intent Detection| AI{Groq LLM Client}
    AI -->|Extract JSON| Backend
    Backend -->|Write Record| DB[(PostgreSQL Database)]
    Backend -->|Response fields + message| Frontend
    Frontend -->|Update Redux State| UI[HCP Dashboard Form]
```

---

## 💻 Tech Stack

### Frontend
* **React (Vite):** Highly responsive, single-page application interface.
* **Redux Toolkit:** Predictable global state management.
* **Axios:** Asynchronous HTTP communications.
* **Web Speech API:** Browser-native speech-to-text input.

### Backend
* **FastAPI:** High-performance, asynchronous REST API.
* **SQLAlchemy:** Python SQL Toolkit and Object-Relational Mapper (ORM).
* **LangGraph (Ready/Inspired):** State graph definition for modular AI tools.

### Database
* **PostgreSQL:** Reliable relational database for storing logged interactions.

### AI Engine
* **Groq SDK:** Powered by the ultra-fast Llama 3.3 70B model for real-time JSON extraction.

---

## 📁 Project Structure

```text
ai-first-crm/
├── frontend/                 # React Frontend
│   ├── src/
│   │   ├── api/             # Chat API Axios configurations
│   │   ├── components/      # Chatbot, input buttons, and dashboard forms
│   │   ├── redux/           # Redux Toolkit store and slices
│   │   ├── App.jsx          # App Entry point
│   │   └── index.css        # Dashboard and Assistant Styles
│   └── package.json
│
├── backend/                  # FastAPI Backend
│   ├── api/                 # Endpoint routers (chat API)
│   ├── db/                  # PostgreSQL Database models & connection
│   ├── agent/               # LangGraph files (graph, router, state, tools)
│   ├── llm/                 # Groq client integration
│   ├── utils/               # Date parsing & helper utilities
│   ├── main.py              # FastAPI server startup file
│   └── requirements.txt     # Python dependencies
│
├── README.md                 # Project Documentation
└── recording_script.md       # Step-by-step video presentation script
```

---

## ⚙️ Getting Started

### Prerequisites
* [Node.js](https://nodejs.org/) (v18 or higher)
* [Python](https://www.python.org/) (v3.10 or higher)
* [PostgreSQL](https://www.postgresql.org/) (installed and running locally)

---

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the `backend/` directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   DATABASE_URL=postgresql://postgres:username_or_password@localhost/hcp_crm
   ```

5. **Start the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```
   * The backend will run at: `http://127.0.0.1:8000`
   * View the API interactive Swagger documentation at: `http://127.0.0.1:8000/docs`

---

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the Vite development server:**
   ```bash
   npm run dev
   ```
   * The frontend application will run at: `http://localhost:5173`

---

## 🧪 Sample Test Cases

Copy and paste these commands into the AI Assistant chatbot to test the workflow:

| Tool | Sample Input | Expected Behavior |
| :--- | :--- | :--- |
| **Log Interaction** | `Today I met Dr Smith. Discussed Product X. Shared brochure. Doctor sentiment was Positive.` | Dashboard form populates with name, discussion topic, and positive sentiment. |
| **Edit Interaction** | `Change sentiment to Negative.` | The sentiment field on the dashboard updates to "Negative" while other fields remain unchanged. |
| **Generate Follow-Ups** | `Generate follow up actions` | The assistant outputs suggestions and displays them in the follow-up section. |
| **Summarize Interaction**| `Summarize interaction` | The assistant outputs a summary message and updates the outcomes box. |
| **Recommend Materials** | `Recommend materials` | Suggests specific documentation relevant to the topic discussed. |

---

## ✍️ Author

* **Mahesh Gayakwad**
* BCA Graduate – 2026
* AI-First CRM HCP Module Assignment Submission