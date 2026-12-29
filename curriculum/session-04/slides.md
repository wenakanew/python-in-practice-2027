---
marp: true
theme: default
paginate: true
header: "Python in Practice 2027 · GDG on Campus Zetech"
footer: "Session 4: The Python Build Challenge (3:00 – 4:30 PM EAT)"
style: |
  section {
    background-color: #0b1220;
    color: #f1f5f9;
    font-family: 'Segoe UI', system-ui, sans-serif;
  }
  h1, h2 { color: #38bdf8; }
  code { background: #1e293b; color: #5eead4; padding: 0.1em 0.3em; border-radius: 4px; }
  strong { color: #2dd4bf; }
---

# The Python Build Challenge
## From Idea to Working Prototype

**Session 4 · 3:00 PM – 4:30 PM EAT (90 min)**  
Python in Practice 2027 · GDG on Campus Zetech

---

## Your Mission

In teams of **5–8 developers**, design, build, test, and demo a small, working Python prototype that solves a real problem.

- Bring together clean code (Session 1), APIs (Session 2), or safe AI adapters (Session 3).
- Focus on **learning and shipping a clean slice**, not building a huge unfinished app.

---

## 6 Suggested Themes

1. **Campus Event Management API**
2. **Developer Support Triage Assistant**
3. **Python Learning Resource Finder** *(starter scaffold ready!)*
4. **Student Productivity Automation Tool**
5. **Data Insights Mini-Application**
6. **Open-Source Repository Utility**

---

## Exact 90-Minute Timeline

- **3:00 – 3:10 PM (10 min):** Problem identification
- **3:10 – 3:20 PM (10 min):** Planning & team roles
- **3:20 – 3:55 PM (35 min):** Implementation
- **3:55 – 4:10 PM (15 min):** Testing & debugging
- **4:10 – 4:25 PM (15 min):** Demonstrations & reflection
- **4:25 – 4:30 PM (5 min):** Submission & wrap-up

---

## Required Deliverables Checklist

- Project name, problem statement, & intended user
- Runnable Python source code + `README.md` with setup steps
- **At least one test or validation check** (`pytest`)
- Live demonstration
- **Known limitations** + **future improvements**

---

## Evaluation Rubric (Constructive Feedback)

| Criterion | Weight |
|---|---:|
| Problem clarity & usefulness | **20%** |
| Python implementation | **30%** |
| Testing & reliability | **20%** |
| Collaboration & technical explanation | **15%** |
| Documentation & responsible practices | **15%** |

*Learning challenge — focused on feedback and growth, not monetary prizes.*

---

## Ready? Copy the Starter & Build!

```bash
cp -r curriculum/session-04/starter-project my-team-project
cd my-team-project
pytest
python -m app.main --topic backend
```

Ask your mentor early if you get stuck — happy building!
