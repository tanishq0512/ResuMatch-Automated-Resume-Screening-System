# 🎯 ResuMatch - Automated Resume Screening System

An AI-powered resume screening platform that parses, scores, and ranks resumes against job descriptions using NLP and semantic similarity matching.

Built with **React.js**, **FastAPI**, **spaCy**, and **Sentence-BERT**.

---

## 📸 Screenshots

> _Screenshots will be added soon._

<!-- 
Add screenshots here later:
![Homepage](./screenshots/homepage.png)
![Job Description Form](./screenshots/form.png)
![Results Table](./screenshots/results.png)
-->

---

## 🚀 Features

- 📄 **PDF Resume Parsing** — Extract text from PDF resumes using PyPDF2
- 🧠 **NLP-Based Information Extraction** — Uses spaCy NER with a 2000+ skill pattern ruleset to extract:
  - Technical skills
  - Soft skills
  - Educational degrees
  - Academic majors
  - Years of experience
  - Email & phone numbers
- ⚡ **Semantic Job Matching** — Uses Sentence-BERT embeddings and cosine similarity to match resumes with job descriptions
- 📊 **Weighted Scoring Engine** — Combines multiple sub-scores for accurate ranking:
  - Job Description Match (30%)
  - Skills Match (25% — hard skills 80% + soft skills 20%)
  - Experience (15%)
  - Degree Match (10%)
  - Education/Major Match (10%)
  - Soft Skills (10%)
- 🎨 **Modern UI** — Responsive React frontend with Tailwind CSS
- 📤 **Multi-Resume Upload** — Process multiple resumes concurrently and rank them
- 🔍 **Detailed Results** — View extracted information and per-metric breakdown

---

## 🛠️ Tech Stack

### Frontend
- **React.js** (v18) — UI framework
- **Vite** — Build tool
- **Tailwind CSS** — Styling
- **React Router** — Client-side routing
- **Lucide React** — Icons

### Backend
- **FastAPI** — REST API framework
- **Uvicorn** — ASGI server
- **spaCy** (v3.7.5) — NLP & Named Entity Recognition
- **Sentence-Transformers** — Semantic embeddings (all-MiniLM-L6-v2 model)
- **PyTorch** — Deep learning backend
- **scikit-learn** — Cosine similarity computation
- **PyPDF2** — PDF text extraction
- **Pandas / NumPy** — Data manipulation

---

## 📂 Project Structure

```
Resume_Screening/
│
├── frontend/                    # React frontend
│   ├── src/
│   │   ├── components/          # Reusable UI components
│   │   │   ├── Navbar/
│   │   │   ├── Footer/
│   │   │   ├── Landing/         # Hero, Features, Technology
│   │   │   ├── Rank/            # Results table
│   │   │   └── Screener/        # File upload, results
│   │   ├── pages/               # Route pages (Landing, Rank, FAQ)
│   │   ├── images/              # Static assets
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── server/                      # FastAPI backend
│   ├── model/                   # Scoring modules
│   │   ├── degreeScore.py
│   │   ├── descriptionScore.py
│   │   ├── experienceScore.py
│   │   ├── majorScore.py
│   │   ├── skillScore.py
│   │   └── softSkillScore.py
│   ├── app.py                   # Main FastAPI application
│   ├── extractInformation.py    # Resume parsing logic
│   ├── test.py                  # Cosine similarity utility
│   ├── jz_skill_patterns.jsonl  # 2000+ skill patterns for spaCy
│   ├── requirements.txt         # Full dependencies
│   └── requirements_slim.txt    # Lightweight dependencies (recommended)
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- **Python 3.11** (recommended — Python 3.12+ may have compatibility issues)
- **Node.js v18+** (with npm)
- **Git**

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/Resume_Screening.git
cd Resume_Screening
```

### 2️⃣ Backend Setup

Navigate to the server folder:
```bash
cd server
```

Create and activate a virtual environment using Python 3.11:
```bash
py -3.11 -m venv env
```

**On Windows (PowerShell):**
```bash
.\env\Scripts\activate
```

**On macOS/Linux:**
```bash
source env/bin/activate
```

Upgrade pip and install dependencies:
```bash
python -m pip install --upgrade pip
pip install --default-timeout=1000 -r requirements_slim.txt
```

> ⏳ Installation takes ~10-15 minutes as it downloads PyTorch (~200 MB), spaCy models (~587 MB), and other packages.

Start the backend server:
```bash
uvicorn app:app --reload
```

✅ Backend runs at `http://127.0.0.1:8000`

### 3️⃣ Frontend Setup

Open a **new terminal** and navigate to the frontend folder:
```bash
cd frontend
npm install
npm run dev
```

✅ Frontend runs at `http://localhost:5173`

---

## 🧪 How to Use

1. Open `http://localhost:5173` in your browser
2. Click **"Submit Your Resume"** on the homepage OR **"Screen"** in the navbar
3. Fill in the **Job Description form**:
   - Job Title (e.g., `Full Stack Developer`)
   - Job Description (paste the JD text)
   - Required Degree, Education/Major
   - Skills & Soft Skills (add multiple)
   - Required Experience (in years)
4. Upload one or more PDF resumes (drag-and-drop or click "Choose Files")
5. Click **"Screen Resume"**
6. Wait 30-60 seconds for processing
7. View the ranked results table with:
   - Overall compatibility score
   - Per-metric breakdown
   - Extracted candidate information (click "Show Summary")

---

## 🧠 How It Works

### 1. Resume Text Extraction
Uploaded PDFs are parsed using **PyPDF2** to extract raw text.

### 2. Information Extraction
- **spaCy NER** with a custom `EntityRuler` (loaded with 2000+ skill patterns) identifies skills, degrees, and majors.
- **Regex** patterns extract email addresses and phone numbers.
- **Date range parsing** with `dateutil` calculates years of experience.

### 3. Semantic Matching
- The job description and resume text are converted to embeddings using **Sentence-BERT** (`all-MiniLM-L6-v2`).
- **Cosine similarity** is computed between the vectors to score the overall match.

### 4. Sub-Scoring
Each dimension (skills, soft skills, degree, major, experience) is scored independently:
- **Skills/Soft Skills:** Binary vectorization + cosine similarity
- **Degree:** Rule-based hierarchy (Bachelor < Master < PhD)
- **Major:** Word-boundary matching + cosine similarity
- **Experience:** Ratio of extracted years to required years

### 5. Weighted Final Score
```
Final Score = 0.30 × Description Match
            + 0.25 × Skills Score (80% hard + 20% soft)
            + 0.15 × Experience Score
            + 0.10 × Degree Score
            + 0.10 × Major Score
            + 0.10 × Soft Skills Score
```

---

## ⚠️ Known Limitations

- **PDF parsing quality varies** — Some PDFs with non-standard text encoding (missing spaces between words) may lead to incomplete extraction.
- **English-only support** — spaCy model is trained on English resumes.
- **Regex-based date extraction** — May occasionally pick up unintended date ranges from projects.
- **No custom NER fine-tuning** — Uses spaCy's pretrained `en_core_web_lg` model with rule-based skill patterns.

---

## 🔮 Future Improvements

- Switch to `pdfplumber` for better PDF text extraction
- Fine-tune spaCy NER on labeled resume dataset for improved entity recognition
- Add support for DOCX file uploads
- Implement caching for faster repeated queries
- Add authentication for multi-user support
- Deploy to cloud (AWS/Render/Vercel)

---

## 📜 License

This project is for educational purposes.

---

## 👨‍💻 Author

**Juvvalapalli Tanishq**
- GitHub: [@your-github-username](https://github.com/your-github-username)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/your-profile)

---

## 🙏 Acknowledgments

- Original project inspiration and base architecture from open-source ResuMatch project
- spaCy skill patterns from the community-contributed `jz_skill_patterns.jsonl`
- Sentence-Transformers by [UKPLab](https://github.com/UKPLab/sentence-transformers)

---

⭐ If you found this project helpful, please give it a star!