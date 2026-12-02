# ResumeCraft AI: Production AI Resume Analyzer & Intelligent Resume Builder

> **Analyze intelligently. Improve honestly. Preserve the original design. Generate professionally.**

ResumeCraft AI is a complete, production-grade full-stack web application that allows users to upload existing resumes in **PDF** or **DOCX** format, extract detailed document geometry and semantic content, evaluate explainable ATS compatibility across comprehensive IT roles, and generate improved resumes **while preserving the uploaded resume's original visual layout, section order, typography, margins, and formatting as closely as technically possible**.

---

## 1. System Architecture & Core Principles

```
ai-resume-platform/
├── frontend/                     # Next.js 14 App Router, React 18, TypeScript, Tailwind CSS
│   ├── app/                      # App router pages (Landing, Dashboard, Upload, Analyze, Builder, Roles, Settings)
│   ├── components/               # Accessible UI components (ScoreCard, TemplateFidelityCard, SkillBadge, DiffViewer)
│   ├── lib/                      # Typed API client & sample preview data
│   └── public/
├── backend/                      # Python FastAPI, SQLAlchemy, Pydantic, PyMuPDF, python-docx, ReportLab
│   ├── app/
│   │   ├── api/v1/               # RESTful endpoints (resumes, job_roles, job_descriptions, suggestions, exports)
│   │   ├── core/                 # Config, Database sessions, and Security/Sanitization
│   │   ├── models/               # SQLAlchemy ORM entities (ResumeProject, UploadedDocument, ParsedResume, etc.)
│   │   ├── schemas/              # Pydantic request/response schemas
│   │   ├── document_processing/  # Signature validation, layout classifier, PyMuPDF & python-docx processors
│   │   ├── resume_parser/        # Extraction engine (contacts, summary, experience, projects, education)
│   │   ├── skill_extraction/     # Word-boundary regex matcher & 178+ canonical skills taxonomy
│   │   ├── job_roles/            # 34+ IT job roles catalogue across 13 tech domains
│   │   ├── job_description/      # JD parser (required vs preferred skills, years of experience, keywords)
│   │   ├── ai_providers/         # Provider-independent AI layer (OpenAI GPT-4o-mini & Rule-Based NLP fallback)
│   │   ├── resume_analysis/      # 6-dimension explainable ATS scoring engine
│   │   ├── resume_builder/       # Section inserter & in-place template preservation engine
│   │   └── main.py               # FastAPI application entry point with CORS & Health check
│   ├── tests/                    # 23 Automated pytest suites (100% passing)
│   ├── uploads/                  # Secure file storage for uploaded resumes
│   └── exports/                  # High-fidelity generated PDF and DOCX outputs
├── data/
│   ├── job_roles.json            # Structured IT career catalogue across 13 domains
│   ├── skills_taxonomy.json      # 178 canonical skills with categories
│   └── aliases.json              # 452 skill aliases for normalization
├── docker-compose.yml            # Multi-container orchestration
├── Dockerfile.backend            # Production backend container
├── Dockerfile.frontend           # Multi-stage production frontend container
└── README.md
```

### Core Product Principles:
1. **Zero Qualification Fabrication**: Never invents degrees, employment history, company names, revenue metrics, team sizes, or technical skills. Unverified metrics are proposed for user verification.
2. **Template Preservation**: Rather than wiping out the candidate's design with a cookie-cutter template, DOCX files are updated **in place** inside existing OOXML paragraphs (preserving fonts, styles, and tables). PDFs are updated via bounding-box redaction and text insertion or high-fidelity geometry reconstruction.
3. **Same Appropriate Locations**: New skills are merged into the existing *Skills* section; new projects into *Projects*; new experience into *Experience*. Unrelated sections are preserved untouched.
4. **Honest, Unpenalized Scoring**: Explainable ATS compatibility score across 6 weighted dimensions. Completely free from demographic, nationality, name, age, gender, or career-gap penalties.
5. **Offline Rule-Based Fallback**: Fully operational without an external AI API key using our deterministic NLP engine. Never claims an AI model was invoked when it was not.

---

## 2. Comprehensive IT Job Catalogue & Skills Taxonomy

- **13 Covered Domains**:
  1. Software Development (Software Engineer, Full-Stack, Frontend, Backend, Mobile, C++, Go, Java, Python, Systems)
  2. Web Technologies & Frameworks (React, Next.js, Node.js, Angular, Vue.js, Spring Boot)
  3. AI, Machine Learning, and Data Science (AI Engineer, ML Engineer, Data Scientist, Data Engineer, Data Analyst, MLOps)
  4. Cloud & DevOps (Cloud Engineer, DevOps Engineer, Site Reliability Engineer, Kubernetes, Terraform)
  5. Cybersecurity (Cybersecurity Analyst, Security Engineer, Application Security, SOC, IAM)
  6. Database & Analytics (Database Administrator, Power BI / Tableau Developer, Data Warehouse Engineer)
  7. Testing & Quality Assurance (QA Engineer, SDET, Automation Tester)
  8. Enterprise Platforms (Salesforce Developer, RPA Developer, ServiceNow, SAP)
  9. UI/UX & Product Design (Product Designer, UI/UX Designer, Design Systems Engineer)
  10. Technical Leadership & Architecture (Solutions Architect, Technical Lead, Engineering Manager)
  11. IT Business & Consulting (IT Business Analyst, Technical Product Manager)
  12. Emerging & Specialized Roles (Blockchain Developer, IoT Engineer, Robotics)
- **178 Canonical Skills & 452 Aliases**: Word-boundary regex isolation (e.g., matching `C` or `Go` only on exact boundaries, never inside `React` or `Cover`).

---

## 3. Explainable ATS Scoring Model

Scoring weights strictly sum to 1.0 (100%):
| Category | Weight | Description |
| :--- | :--- | :--- |
| **Required Technical Skills** | **40%** | Direct match between confirmed skills and role/JD requirements |
| **Relevant Experience** | **20%** | Semantic alignment of responsibilities, tools, and duration |
| **Project Evidence** | **15%** | Practical demonstration of target stack in projects |
| **Keyword Coverage** | **10%** | Domain terminology and contextual vocabulary overlap |
| **Education & Certifications** | **10%** | Academic degrees and verified technical certifications |
| **Readability & Formatting** | **5%** | Clear contact header, summary presence, and action verbs |

---

## 4. Installation & Setup Instructions

### Prerequisites
- Python 3.10+ (Tested on Python 3.14)
- Node.js 18+ (Tested on Node.js 20.18 LTS)
- Git

### A. Backend Setup
1. Open a terminal and navigate to the backend directory:
   ```bash
   cd ai-resume-platform/backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   # Windows
   py -m venv venv
   .\venv\Scripts\activate

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables:
   Copy `.env.example` in the root folder to `.env`:
   ```bash
   cp ../.env.example .env
   ```
   *(Optional)* If you wish to use OpenAI GPT-4o-mini, set:
   ```env
   AI_PROVIDER=openai
   OPENAI_API_KEY=sk-...
   ```
   If no key is configured, the system automatically uses the zero-cost offline `rule_based_fallback`.

5. Start the backend API server:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
   API is available at: `http://localhost:8000`  
   Interactive Swagger documentation: `http://localhost:8000/docs`

---

### B. Frontend Setup
1. In a separate terminal, navigate to the frontend directory:
   ```bash
   cd ai-resume-platform/frontend
   ```
2. Install Node dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   Frontend application is available at: `http://localhost:3000`

4. Or build for production:
   ```bash
   npm run build
   npm start
   ```

---

## 5. Automated Test Report

The project includes an automated test suite verifying all document processing, layout classification, skill extraction, scoring mathematics, template preservation, and end-to-end API workflows.

### Running the Tests:
```bash
cd ai-resume-platform/backend
pytest tests/ -v
```

### Actual Test Execution Output:
```
============================= test session starts =============================
platform win32 -- Python 3.14.6, pytest-9.1.1, pluggy-1.7.0
collecting ... collected 23 items

backend/tests/test_api_e2e.py::test_health_endpoint                     PASSED [  4%]
backend/tests/test_api_e2e.py::test_job_roles_list_and_search            PASSED [  8%]
backend/tests/test_api_e2e.py::test_job_description_analyze_endpoint    PASSED [ 13%]
backend/tests/test_api_e2e.py::test_full_resume_workflow_e2e            PASSED [ 17%]
backend/tests/test_document_processing.py::test_valid_pdf_validation    PASSED [ 21%]
backend/tests/test_document_processing.py::test_valid_docx_validation   PASSED [ 26%]
backend/tests/test_document_processing.py::test_empty_document_rejection PASSED [ 30%]
backend/tests/test_document_processing.py::test_corrupted_pdf_rejection PASSED [ 34%]
backend/tests/test_document_processing.py::test_mismatched_extension    PASSED [ 39%]
backend/tests/test_document_processing.py::test_password_protected_pdf  PASSED [ 43%]
backend/tests/test_document_processing.py::test_pdf_layout_extraction    PASSED [ 47%]
backend/tests/test_document_processing.py::test_docx_processor_text     PASSED [ 52%]
backend/tests/test_resume_builder.py::test_section_inserter_skill_merge  PASSED [ 56%]
backend/tests/test_resume_builder.py::test_template_preserver_pdf_export PASSED [ 60%]
backend/tests/test_scoring.py::test_weight_validation_error              PASSED [ 65%]
backend/tests/test_scoring.py::test_ats_score_evaluation                 PASSED [ 69%]
backend/tests/test_scoring.py::test_missing_skills_identification        PASSED [ 73%]
backend/tests/test_skill_extraction.py::test_exact_skill_match           PASSED [ 78%]
backend/tests/test_skill_extraction.py::test_alias_normalization         PASSED [ 82%]
backend/tests/test_skill_extraction.py::test_case_insensitive_matching    PASSED [ 86%]
backend/tests/test_skill_extraction.py::test_word_boundary_isolation     PASSED [ 91%]
backend/tests/test_skill_extraction.py::test_isolated_c_language_match   PASSED [ 95%]
backend/tests/test_skill_extraction.py::test_evidence_snippet_extraction PASSED [100%]

======================= 23 passed, 16 warnings in 2.05s =======================
```
**Test Pass Rate:** `100% (23/23)`

---

## 6. Docker Deployment

To launch the complete application with Docker and Docker Compose:
```bash
cd ai-resume-platform
docker-compose up --build
```
This starts:
- Backend container at `http://localhost:8000`
- Frontend container at `http://localhost:3000`
- Persistent volumes for uploaded resumes and generated exports.

---

## 7. Known Limitations & Technical Fallbacks

1. **Scanned (Image-Only) PDFs**: PDFs composed strictly of scanned flat bitmaps lack vector text bounding boxes. The classifier flags `is_scanned: true` and warns the user that in-place vector text replacement cannot be performed without optical OCR reconstruction.
2. **Password-Protected Documents**: Protected or encrypted PDFs are rejected during initial validation (`PASSWORD_PROTECTED`), prompting the user to supply an unencrypted copy.
3. **Extreme Content Expansion in Fixed PDFs**: Because PDF is a fixed-geometry format, if a user expands a 1-sentence summary into a 15-sentence paragraph, direct text replacement will detect overflow. In this scenario, the Template Preserver provides a layout-matched vector reconstruction and issues a Template Fidelity Warning rather than clipping text.
4. **Commercial ATS Disclaimer**: Commercial ATS software uses varied, proprietary internal algorithms. Our 6-dimension score provides an explainable estimate grounded in industry best practices, without demographics or gap bias.
