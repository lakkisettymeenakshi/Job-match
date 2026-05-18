# AI Job Matcher

AI-powered job matching platform that scans live engineering jobs from multiple company career portals and matches them against uploaded resumes.

---

## Features

- Upload PDF resume
- Extract technical skills automatically
- Search live jobs from:
  - Greenhouse
  - Lever
  - RemoteOK
- Match jobs against resume skills
- Filter software engineering jobs
- Remove irrelevant/non-technical jobs
- Prioritize sponsorship-related keywords
- Direct apply links
- Recent job filtering

---

## Tech Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- FastAPI

### APIs / Sources
- Greenhouse APIs
- Lever APIs
- RemoteOK API

---

## Project Structure

```text
ai-job-matcher/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│
├── .gitignore
├── README.md
```

---

## Installation

### Clone Repository

```bash
git remote add origin https://github.com/lakkisettymeenakshi/Job-match.git
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows

```bash
.\venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install fastapi uvicorn pdfplumber requests python-multipart
```

---

## Run Backend

```bash
cd backend
python -m uvicorn main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

---

## Run Frontend

Open:

```text
frontend/index.html
```

using VS Code Live Server.

---

## How It Works

1. Upload resume PDF
2. Resume text is extracted
3. Skills are detected
4. Live jobs are fetched
5. Jobs are ranked by match score
6. Direct apply links are displayed

---

## Future Improvements

- Semantic AI matching
- Firebase integration
- Saved jobs
- Job tracking
- Resume tailoring
- Remote-only filtering
- H1B sponsorship prioritization
- Dashboard analytics

---

## Disclaimer

This project is intended for educational and portfolio purposes.

---

## Author

Meenakshi Lakkisetty