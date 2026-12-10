# 🚀 CareerLens — AI-Powered Resume Scoring & Adaptive Career Guidance Platform

\<p align="center">   \<strong>An intelligent career platform for resume analysis, ATS scoring, skill gap detection, and personalized career guidance.\</strong> \</p>

\<p align="center">   🌐 \<strong>Live Website:\</strong>   \<a href="[https://career-lens-pearl.vercel.app/](https://career-lens-pearl.vercel.app/)">CareerLens\</a> \</p>

---

## 📌 Project Overview

CareerLens is a full-stack career development platform featuring a **100% deterministic ATS scoring engine**, explainable role recommendations, skill gap analysis, adaptive career roadmaps, learning resources, company discovery, and dedicated recruiter functionality.

The platform helps students and job seekers understand their resume performance, identify missing skills, and plan their career development.

---

## ✨ Key Features

### 1. Deterministic ATS Scoring Engine (100 Points)

- Evaluates resumes using a structured 100-point scoring system.
- Structure & Parsing — 20 points.
- Keyword & Skills Optimization — 30 points.
- Experience Quality — 20 points.
- Content Quality — 15 points.
- ATS Compatibility — 15 points.
- Configurable scoring weights.
- Consistent and explainable scoring results.

### 2. Student & Job Seeker Portal

- PDF and DOCX resume parsing.
- Contact information and section extraction.
- Qualitative role recommendations.
- Strong Fit, Good Fit, and Potential Fit classifications.
- Evidence-based explanations for recommendations.
- Categorized skill gap analysis.
- Adaptive five-phase career learning roadmap.
- Learning resources library.
- Company discovery and hiring information.

### 3. Company & Recruiter Portal

- Job posting creation.
- Required and preferred skill configuration.
- Candidate search with multiple filters.
- Job-profile candidate matching.
- Transparent candidate matching scores.
- Candidate contact requests.
- Candidate privacy and recruiter discovery settings.

### 4. Admin Dashboard

- User statistics.
- Resume statistics.
- Active job statistics.
- Contact request monitoring.
- Average ATS score monitoring.
- Interactive ATS category weight configurator.

### 5. Demo Mode

- Student Demo Account.
- Recruiter Demo Account.
- Admin Demo Account.
- Quick access to different platform roles.

---

## 🛠️ Technology Stack

### Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT Authentication

### Database & Storage

- PostgreSQL
- Supabase
- Supabase Storage
- SQLite (local development fallback)

### AI & Resume Processing

- Deterministic ATS Algorithm
- Resume Parsing
- Skill Extraction
- Career Recommendation Engine
- Adaptive Roadmap Generation
- Candidate Matching Engine

### Deployment & Tools

- Git & GitHub
- Vercel
- Render
- Supabase

---

## 📂 Project Structure

```text
CareerLens/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── seed_data.py
│   │
│   ├── services/
│   │   ├── resume_parser.py
│   │   ├── ats_engine.py
│   │   ├── skill_extractor.py
│   │   ├── career_engine.py
│   │   ├── roadmap_engine.py
│   │   ├── candidate_matcher.py
│   │   └── storage.py
│   │
│   ├── routers/
│   ├── tests/
│   │   └── test_ats_engine.py
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── lib/
│   └── package.json
│
├── .env.example
└── README.md
```

---

## ⚙️ Local Installation & Setup

### Prerequisites

Make sure you have installed:

- Python 3.10+
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/MohammadZaid330/CareerLens.git
cd CareerLens
```

### 2. Setup Backend

```bash
cd backend
python -m pip install -r requirements.txt
```

Start the FastAPI backend:

```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Backend runs at:

```text
http://127.0.0.1:8000
```

### 3. Setup Frontend

Open another terminal:

```bash
cd frontend
npm install
```

Create or configure the frontend environment variable:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api/v1
```

Start the frontend:

```bash
npm run dev
```

Frontend runs at:

```text
http://localhost:3000
```

### 4. Run Tests

From the backend directory:

```bash
python -m pytest tests/test_ats_engine.py -v
```

---

## 🔐 Environment Configuration

The application uses environment variables for configuration.

### Backend Variables

| Variable                    | Purpose                          |
| --------------------------- | -------------------------------- |
| `PORT`                      | Backend server port              |
| `SECRET_KEY`                | JWT authentication secret        |
| `DATABASE_URL`              | Database connection              |
| `CORS_ORIGINS`              | Allowed frontend origins         |
| `SUPABASE_URL`              | Supabase project URL             |
| `SUPABASE_SERVICE_ROLE_KEY` | Private Supabase server-side key |

### Frontend Variables

| Variable              | Purpose              |
| --------------------- | -------------------- |
| `NEXT_PUBLIC_API_URL` | Backend API endpoint |

**Security Notice:** Never commit actual database passwords, JWT secrets, or Supabase Secret Keys to GitHub. Use environment variables for production configuration.

---

## 👤 Demo Accounts

The following demo accounts are available:

| Role      | Email                                                          | Password    |
| --------- | -------------------------------------------------------------- | ----------- |
| Student   | [student@careerlens.demo](mailto\:student@careerlens.demo)     | password123 |
| Recruiter | [recruiter@careerlens.demo](mailto\:recruiter@careerlens.demo) | password123 |
| Admin     | [admin@careerlens.demo](mailto\:admin@careerlens.demo)         | password123 |

Use demo accounts for evaluation only. Avoid uploading personal or sensitive resumes to publicly accessible demo accounts.

---

## 🧪 Testing

The project includes automated ATS engine tests using Pytest.

```bash
cd backend
python -m pytest tests/test_ats_engine.py -v
```

The ATS engine is deterministic: identical resume inputs and scoring configurations produce consistent results.

---

## 🚀 Deployment Architecture

```text
                USER
                  |
                  v
          NEXT.JS FRONTEND
               VERCEL
                  |
                  v
             FASTAPI API
               RENDER
                  |
          +-------+-------+
          |               |
          v               v
    POSTGRESQL       SUPABASE STORAGE
     SUPABASE         RESUME FILES
```

---

## 🎯 Project Objectives

- Improve resume quality through structured ATS analysis.
- Help students identify skill gaps.
- Provide personalized career development roadmaps.
- Connect recruiters with suitable candidates.
- Make career guidance more transparent and accessible.

\<p align="center">
&#x20; ⭐ If you find CareerLens interesting, consider giving this repository a star!
\</p>
