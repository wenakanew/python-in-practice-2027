# Python in Practice 2027

**Building with Python, exploring AI and connecting the next generation of developers.**

Official public repository, event website, detailed **6-hour Python technical curriculum**, runnable exercises & tests, presentation slides, sponsorship prospectus, mentor handbook, and downloadable PDF deliverables for **Python in Practice 2027**, organised by **GDG on Campus Zetech**.

---

## Event Overview

| Detail | Information |
|---|---|
| **Event Name** | Python in Practice 2027 |
| **Organiser** | GDG on Campus Zetech (student developer community at Zetech University) |
| **Date & Time** | Friday, June 18, 2027 · 8:00 AM – 5:00 PM EAT (UTC+3) |
| **Proposed Venue** | Zetech University, Ruiru, Kiambu County, Kenya *(subject to confirmation)* |
| **Expected Attendance** | 60 participants |
| **Planned Mentors** | 6 volunteer mentors (target **10:1** participant-to-mentor ratio; *open positions, not yet confirmed*) |
| **Technical Instruction** | **6 hours exactly** (4 × 90-minute hands-on sessions; breaks, lunch, panel, opening & closing excluded) |
| **Format** | One-day, in-person, hands-on Python workshop with live coding, collaborative development & practitioner panel |
| **Registration** | [Register on GDG Community](https://gdg.community.dev/events/details/google-gdg-on-campus-zetech-university-ruiru-kenya-presents-python-in-practice-2027/) |
| **License** | [MIT License](LICENSE) |

> **Branding & Confirmation Notice:** GDG on Campus Zetech is the event organiser. Google is **not** funding, sponsoring, or officially endorsing this particular event. Contributors from Microsoft, Google, Google Developer Experts, Microsoft Developer Advocates, industry engineering teams, and the Python community are **potential invited contributors** whose participation is not yet confirmed. Venue details, mentor roster, and the additional **USD 300** prospective sponsorship target remain **subject to confirmation**.

---

## Quick Navigation for Reviewers & Participants

- **For PSF Grant Reviewers**
  - [Full Event Agenda (exact 6h instructional breakdown)](docs/agenda.md)
  - [Detailed Curriculum Overview](docs/curriculum/index.md) · [PDF (22 pages)](deliverables/curriculum/python-in-practice-2027-detailed-curriculum.pdf)
  - [Sponsorship Prospectus](docs/sponsorship/prospectus.md) · [Planning Budget (USD 1,800)](docs/sponsorship/budget.md) · [PDF (10 pages)](deliverables/sponsorship/python-in-practice-2027-sponsorship-prospectus.pdf)
  - [Code of Conduct](CODE_OF_CONDUCT.md) & [Reporting Procedure](docs/reporting-procedure.md)
  - [PSF-Aligned Post-Event Reporting Template](docs/follow-up/reporting-template.md)
- **For Workshop Participants**
  - [Participant Preparation & Installation Guide](docs/participant-guide.md) ([Windows](resources/installation/windows.md) · [macOS](resources/installation/macos.md) · [Linux](resources/installation/linux.md) · [Lightweight Setup](resources/installation/lightweight-setup.md))
  - [Combined Participant Workbook PDF (15 pages)](deliverables/workbooks/python-in-practice-2027-participant-workbook.pdf)
  - [Troubleshooting Common Issues](resources/troubleshooting/common-issues.md)
  - [Runnable Exercises & Solutions (`curriculum/`)](curriculum/README.md)
- **For Mentors & Facilitators**
  - [Mentor Handbook](docs/mentors/mentor-handbook.md) · [Mentor Recruitment](docs/mentors/mentor-recruitment.md) · [Profile Template](docs/mentors/mentor-profile-template.md)
  - [Facilitator & Mentor Guide PDF (16 pages)](deliverables/workbooks/python-in-practice-2027-facilitator-guide.pdf)

---

## Technical Curriculum (6 Hours Hands-On)

| Session | Time (EAT) | Duration | Topic & Runnable Code | Slides (PDF) |
|---|---|---:|---|---|
| **Session 1** | 9:15 – 10:45 AM | 90 min | [Python Under the Hood](docs/curriculum/session-01-python-under-the-hood.md) · [`curriculum/session-01/`](curriculum/session-01/README.md) | [Slides](deliverables/slides/session-01-slides.pdf) |
| **Session 2** | 11:00 AM – 12:30 PM | 90 min | [From Code to Production — APIs](docs/curriculum/session-02-python-apis.md) · [`curriculum/session-02/`](curriculum/session-02/README.md) | [Slides](deliverables/slides/session-02-slides.pdf) |
| **Session 3** | 1:15 – 2:45 PM | 90 min | [Python Meets AI](docs/curriculum/session-03-python-ai.md) · [`curriculum/session-03/`](curriculum/session-03/README.md) | [Slides](deliverables/slides/session-03-slides.pdf) |
| **Session 4** | 3:00 – 4:30 PM | 90 min | [The Python Build Challenge](docs/curriculum/session-04-build-challenge.md) · [`curriculum/session-04/`](curriculum/session-04/README.md) | [Slides](deliverables/slides/session-04-slides.pdf) |

All exercises run locally on **Python 3.11+** with **no paid API subscriptions required**.

---

## Downloadable PDF Deliverables

| Document | Pages | Path |
|---|---:|---|
| Detailed Technical Curriculum | 22 | [`deliverables/curriculum/python-in-practice-2027-detailed-curriculum.pdf`](deliverables/curriculum/python-in-practice-2027-detailed-curriculum.pdf) |
| Combined Participant Workbook | 15 | [`deliverables/workbooks/python-in-practice-2027-participant-workbook.pdf`](deliverables/workbooks/python-in-practice-2027-participant-workbook.pdf) |
| Facilitator & Mentor Guide | 16 | [`deliverables/workbooks/python-in-practice-2027-facilitator-guide.pdf`](deliverables/workbooks/python-in-practice-2027-facilitator-guide.pdf) |
| Sponsorship Prospectus | 10 | [`deliverables/sponsorship/python-in-practice-2027-sponsorship-prospectus.pdf`](deliverables/sponsorship/python-in-practice-2027-sponsorship-prospectus.pdf) |
| Full Event Agenda | 8 | [`deliverables/workbooks/python-in-practice-2027-full-event-agenda.pdf`](deliverables/workbooks/python-in-practice-2027-full-event-agenda.pdf) |
| Session 1–4 Widescreen Slide Decks | 41 | [`deliverables/slides/`](deliverables/README.md) |

---

## Repository Structure

```text
python-in-practice-2027/
├── README.md, LICENSE, CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md
├── pyproject.toml, .gitignore
├── .github/                  # CI workflow, GitHub Pages deploy & issue templates
├── website/                  # Next.js (TypeScript) + Tailwind CSS static event site
├── docs/                     # Event info, agenda, curriculum, sponsorship, mentors, follow-up
├── curriculum/               # Runnable code, starter labs, solutions, pytest suites, guides, Marp slides
│   ├── session-01/           # Python Under the Hood (demo, starter, solutions, tests)
│   ├── session-02/           # FastAPI Event Platform API (starter, solutions, tests)
│   ├── session-03/           # AI Support Triage (mock + optional HTTP adapter, .env.example, tests)
│   └── session-04/           # Build Challenge brief, rubric & runnable starter-project
├── resources/                # OS installation guides, lightweight setup, troubleshooting, further reading
├── deliverables/             # 9 generated PDFs (5 core docs + 4 landscape slide decks)
└── scripts/                  # build-pdfs.py, validate-curriculum.py, validate-links.py
```

---

## Running Locally

### 1. Python Exercises & Automated Tests

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Windows CMD:        .venv\Scripts\activate.bat
# macOS / Linux:      source .venv/bin/activate

pip install -r curriculum/requirements.txt

pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests
pytest -c curriculum/session-02/pytest.ini curriculum/session-02/tests
pytest -c curriculum/session-03/pytest.ini curriculum/session-03/tests
pytest -c curriculum/session-04/starter-project/pytest.ini curriculum/session-04/starter-project/tests
```

### 2. Event Website (`website/`)

```bash
cd website
npm install
npm run dev      # local development at http://localhost:3000
npm run build    # static export to website/out/
```

### 3. Regenerate All PDFs & Run Validators

```bash
python scripts/build-pdfs.py
python scripts/validate-curriculum.py
python scripts/validate-links.py
```

---

## Funding Summary (Proposed Estimates)

| Item | Amount (USD) |
|---|---:|
| Total estimated workshop budget | **1,800** |
| Proposed PSF Grants Program request | 1,500 |
| Additional sponsorship / institutional support being explored | 300 *(prospective, not secured)* |

Full breakdown: [`docs/sponsorship/budget.md`](docs/sponsorship/budget.md).

## Contact

- **Organiser:** GDG on Campus Zetech
- **Partnership / Sponsorship Email:** `[INSERT CONFIRMED ORGANISER EMAIL ADDRESS]` *(placeholder — awaiting confirmation)*
- **Code of Conduct Reporting Email:** `[INSERT CONFIRMED REPORTING EMAIL ADDRESS]` *(placeholder — awaiting confirmation)*
- **Registration:** https://gdg.community.dev/events/details/google-gdg-on-campus-zetech-university-ruiru-kenya-presents-python-in-practice-2027/
