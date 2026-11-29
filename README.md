# CAATS University Counselling & Admissions Portal

A full-stack academic counselling and admissions web portal for CAATS University, evolved from the original Python console project. It combines an authentic university-inspired aesthetic with strict rule-based counselling, robust input validation, and an interactive course enrollment payment gateway.

**Live Portal:** **[https://caatsuniversity-web-app.vercel.app](https://caatsuniversity-web-app.vercel.app)**

Built with a vanilla HTML5/CSS3/JavaScript frontend and a Python HTTP backend (`http.server` / Vercel Python Serverless Functions), backed by **PostgreSQL** (`psycopg`) in production and **stateless HMAC-SHA256 signed cookies**.

---

![CAATS University Homepage](assets/Screenshot%202026-11-20%20000811.png)

---

## Key Features

### 🎓 Rule-Verified Academic Counselling
- **Personalized Pathway Navigation**: Guided flows tailored for school students, college applicants, working learners, and independent skill seekers.
- **B.Tech Engineering**: Six CAATS JEE percentile tiers (Top, Upper, Middle, Lower, Entry, Foundation) and branch allocations mapped from `F_Btech_clg_dep.py`.
- **BCA (Computing)**: Tiered software and IT specializations (AI/ML, Cloud Computing, Cyber Security, Software Development, IoT) from `I_Bca_clg_dep.py`.
- **B.Sc Sciences**: Eight pure and applied science subjects mapped from `G_Bsc_clg_dep.py`.
- **Diploma Engineering**: Fully integrated from `K_diploma_clg_dep.py` with Class 10 percentage verification (minimum 35%) and 5 engineering disciplines (Civil, Mechanical, Electrical, Electronics & Communication, Automobile).
- **School & Career Tracks**: Class 9–12 Boards/Olympiad preparation from `C_school_dep.py`, 6 practical skill tracks, and 4-hour executive master classes from `D_work_dep.py`.

### 💳 Interactive Course Payment Gateway
- **Flexible Tuition Schedules**: Semester-wise, Half-Yearly, Yearly (with annual value savings), and Full Program payments mapped from `L_bat_prch.py`.
- **Live Virtual Card Preview**: Dynamic credit/debit card mockup with real-time 16-digit formatting (`XXXX XXXX XXXX XXXX`), card brand detection (Visa, Mastercard, RuPay, Amex), expiry masks, and cardholder synchronization.
- **Multiple Payment Channels**: Cards, interactive simulated UPI QR code / VPA address, and Net Banking across major institutions.
- **3D-Secure 2.0 Simulation**: Realistic bursar handshake and batch verification sequence.
- **Digital Bursar Receipts**: Official fee receipt generation with unique transaction IDs (`CAATS-TXN-...`), timestamp, student details, and one-click printable layout.

### 🛡️ Robust Validation & Source Gap Transparency
- **Strict Input Constraints**: Backend and frontend enforcement rejecting negative numbers, scores over 100, non-finite values (`NaN`, `Infinity`), boolean types, and non-numeric characters without silent clamping.
- **Course Eligibility Verification**: Prevents unauthorized degree applications prior to qualification checks.
- **Documented Source Edge Cases**: Explicit notices for known source conflicts and gaps documented in [web-app/SOURCE_RULES.md](web-app/SOURCE_RULES.md):
  - Conflicting BSc 40% Biotechnology rule
  - BCA 70% to below 75% unhandled band
  - Whole-number B.Tech JEE percentile bands
  - Diploma Class 12 33% vs 34% threshold boundary
  - Missing B.Tech Programming branch block at 75–84

### 🔒 Security & Student Workspace
- **Password Protection**: Salted PBKDF2-HMAC-SHA256 password hashing (240,000 iterations).
- **Stateless Session Management**: HMAC-SHA256 signed `HttpOnly`, `SameSite=Lax`, `Secure` cookies (`SESSION_SECRET`) compatible with serverless scaling, paired with parameterized SQL queries.
- **Persistent Student Hub**: PostgreSQL-backed production workspace preserving counselling histories, enrolled batches, and digital bursar receipts across sessions.

---

## Using the Live Portal

1. Open **[https://caatsuniversity-web-app.vercel.app](https://caatsuniversity-web-app.vercel.app)**.
2. Click **Create account** (or **Sign in**) to access your student workspace.
3. Choose **Start counselling** to run through your academic eligibility flow, review your recommendation, and explore the interactive course enrollment & fee receipt gateway.

---

## Project Structure

```text
├── assets/                          # Portal screenshot assets
│   └── Screenshot 2026-11-20 000811.png
├── web-app/                         # Deployed Vercel web application (Root Directory)
│   ├── api/
│   │   └── index.py                 # Vercel Python serverless handler entrypoint
│   ├── app.py                       # REST API, recommendation engine, & DB/session layer
│   ├── app.js                       # Vanilla JavaScript state management & payment modal
│   ├── index.html                   # Semantic HTML5 accessible frontend
│   ├── style.css                    # Collegiate Oxford Navy & Gold responsive design system
│   ├── requirements.txt             # Python dependencies (psycopg[binary])
│   ├── vercel.json                  # Vercel API & static security rewrites
│   ├── .vercelignore                # Files excluded from Vercel deployments
│   └── SOURCE_RULES.md              # Detailed mapping of console source rules & boundaries
├── .env.example                     # Example environment variables (DATABASE_URL, SESSION_SECRET)
├── .gitignore                       # Git ignore rules for secrets, caches, and local DBs
├── A_main.py                        # Original console authentication & flow coordinator
├── B_user_details.py                # Original console profession and age routing
├── C_school_dep.py                  # Original console school department
├── D_work_dep.py                    # Original console skills and master classes
├── E_clg_brch_choos.py              # Original console college course eligibility
├── F_Btech_clg_dep.py               # Original console B.Tech JEE percentile tables
├── G_Bsc_clg_dep.py                 # Original console B.Sc percentage tiers
├── I_Bca_clg_dep.py                 # Original console BCA percentage tiers
├── K_diploma_clg_dep.py             # Original console Diploma engineering rules
├── L_bat_prch.py                    # Original console course batch fee structures
└── README.md                        # Project documentation
```

---

## Design System

The portal adopts an academic collegiate identity:
- **Palette**: Deep Oxford Navy (`#0d233a`), Scholastic Slate Blue (`#184e77` / `#1e6091`), crisp background (`#fbfcfd`), and Warm Gold accents (`#c59247`).
- **Typography**: Modern serif headers (`Playfair Display`) paired with legible sans-serif typography (`DM Sans`).
- **Accessibility**: Meets WCAG AA contrast standards, keyboard navigable forms, and full support for `prefers-reduced-motion`.

---

## Deployment Architecture

- **Hosting**: Deployed on **Vercel** at **[https://caatsuniversity-web-app.vercel.app](https://caatsuniversity-web-app.vercel.app)** with `web-app` configured as the Root Directory.
- **API & Database**: Serverless Python API endpoints (`/api/*`) connect to a managed **PostgreSQL** database via `DATABASE_URL`, with stateless signed cookies secured by `SESSION_SECRET`.
- **Console Archive**: The original console Python files (`A_main.py` – `L_bat_prch.py`) remain untouched in the repository root.
