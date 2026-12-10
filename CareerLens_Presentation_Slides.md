# 📊 CareerLens — Presentation Deck (8 Slides)

---

## 📍 Slide 1: Project Title

### Slide Content:
- **Title**: **CareerLens** — AI-Powered Resume Analyzer & Smart Career Guidance Platform
- **Subtitle**: Bridging the Gap Between Job Seekers, Skill Mastery, and Regional Job Markets
- **Presented By**: [Your Name / Team Name]
- **Domain**: AI / Web Development / HR Tech

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"Good morning/afternoon everyone. Today I am presenting **CareerLens**, an intelligent, full-stack career platform designed to help students analyze their resumes, identify critical skill gaps, discover tech job trends across 35+ cities, and interact with an AI Assistant for instant career guidance."*

---

## 📍 Slide 2: Problem Statement

### Slide Content:
- **Black-Box ATS Engines**: Traditional ATS tools reject resumes without explaining *why* or giving clear scoring metrics.
- **Lack of Actionable Feedback**: Students get rejected but don't know which specific skills they are missing for their target role.
- **No Location-Based Tech Insights**: Job seekers lack clear data on tech skill demand across specific cities (e.g., Bengaluru vs Mumbai vs Tier-2 hubs).
- **Disconnect Between Students & Recruiters**: Employers struggle to filter candidates based on verified skills rather than keyword stuffing.

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"The problem we are solving is simple: Most job seekers upload their resume to ATS software, get rejected, and have no idea why. There is no transparency, no guidance on missing skills, no city-specific job demand data, and no direct connection with recruiters."*

---

## 📍 Slide 3: Solution

### Slide Content:
- **100% Deterministic ATS Engine**: A transparent 100-point scoring algorithm evaluating structure, keywords, experience, and formatting.
- **Qualitative Fit & Skill Gap Analyzer**: Categorizes readiness (Strong Fit, Good Fit, Needs Development) with evidence-based reasoning.
- **AI Career Assistant (Chatbot)**: Real-time interactive AI chat for resume queries, score improvement tips, and roadmap guidance.
- **35+ Job Cities & Market Finder**: Regional tech market insights mapping skills, top hiring roles, and avg salaries across Indian cities.
- **Unified Dual Portal**: Connected ecosystem for Students (learning & roadmaps) and Recruiters (candidate discovery & matching).

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"Our solution is **CareerLens**. We built a platform that gives an instant 100-point transparent ATS score, pinpoints exact missing skills, provides an interactive AI Assistant chatbot for instant guidance, and maps tech job opportunities across 35+ Indian cities."*

---

## 📍 Slide 4: Key Features

### Slide Content:
1. 🤖 **AI Assistant Chatbot**: 24/7 interactive helper answering ATS queries, career advice, and city-wise tech skills.
2. 🏙️ **Tech Job Market & City Finder**: Explore job demand, top roles, and avg packages in 35+ tech hubs (Bengaluru, Mumbai, Pune, Remote, etc.).
3. 💯 **Deterministic 100-Point ATS Engine**: Consistent, reproducible resume scoring across 5 weighted categories.
4. 🗺️ **Adaptive 5-Phase Roadmap**: Tailored learning plan skipping skills the student has already mastered.
5. 🔍 **Recruiter Candidate Matcher**: Allows HRs to post jobs, filter candidate profiles, and send direct contact requests.
6. ⚙️ **Admin Control Panel**: Real-time weight configuration and system performance analytics dashboard.

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"Here are our standout features: First, our **AI Chatbot** gives instant advice. Second, our **Job Cities Explorer** covers 35+ tech hubs. Third, our **ATS Engine** is 100% transparent and deterministic. Plus, we have personalized roadmaps and a recruiter portal."*

---

## 📍 Slide 5: Technology Stack

### Slide Content:
- **Frontend**:
  - **Framework**: Next.js 14 (App Router), React 18
  - **Styling**: Tailwind CSS, Lucide Icons, Glassmorphism UI
  - **State & Client**: TypeScript, Axios
- **Backend**:
  - **API Framework**: Python FastAPI (High performance, async REST API)
  - **Database & ORM**: SQLite / SQLAlchemy
  - **Resume Parser**: PyPDF2, python-docx
  - **Auth & Security**: JWT Authentication, Passlib (Bcrypt hashing)
- **Testing & Tooling**:
  - Pytest (Automated ATS Engine & route validation)

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"For the technology stack, on the frontend we used **Next.js 14** with **Tailwind CSS** for a fast, responsive UI. On the backend, we used **Python FastAPI** for high speed parsing and API routes, connected with **SQLAlchemy** for database management and **Pytest** for testing."*

---

## 📍 Slide 6: Workflow & Architecture

### Slide Content:
```
[ User Uploads Resume ] 
       │
       ▼
[ FastAPI Backend Parsing (PDF/DOCX) & Skill Extraction ]
       │
       ▼
[ Deterministic 100-Pt ATS Engine & Role Recommendation ]
       │
       ▼
[ Student Dashboard & Interactive AI Chatbot ]
       │  ├── View ATS Score & Qualitative Fit
       │  ├── Ask AI Chatbot for Improvement Tips
       │  ├── Explore Job Market by 35+ Cities
       │  └── Access 5-Phase Learning Roadmap
       ▼
[ Recruiter Portal Candidate Search & Direct Match ]
```

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"This workflow diagram shows how data flows: When a student uploads a resume, FastAPI parses the document and extracts skills. The ATS Engine calculates the score, the Fit Engine generates recommendations, and the user gets a personalized dashboard with the AI Chatbot and City Job Finder."*

---

## 📍 Slide 7: Future Scope

### Slide Content:
- ⚡ **Live Job Portal Integration**: API connections with Naukri, LinkedIn, and Indeed for real-time job openings.
- 🎙️ **AI Voice Mock Interviewer**: Interactive mock interviews with voice AI to practice based on resume skill gaps.
- 🌐 **Multilingual Support**: Expanding ATS parsing and AI Chatbot in Hindi, Tamil, Telugu, and regional languages.
- 📱 **Cross-Platform Mobile App**: Developing React Native mobile application for Android & iOS users.
- 🏢 **Enterprise University Analytics**: Campus placement portal for college T&P cells to track student readiness.

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"In the future, we plan to integrate live job APIs like LinkedIn and Naukri, add an AI Voice Mock Interviewer, launch a mobile app, and offer a campus placement dashboard for universities."*

---

## 📍 Slide 8: Thank You

### Slide Content:
- **Thank You!**
- **Questions & Answers (Q&A)**
- **Demo Link**: Available on Localhost / Live Demo
- **GitHub Repository**: [Project Repo Link]
- **Contact Info**: [Your Email / LinkedIn]

> 🗣️ **Speaker Notes (Presenter Script - Kya Bolna Hai):**
> *"Thank you for your time and attention! I am now open to any questions or feedback, and we can move to a live demonstration of CareerLens."*
