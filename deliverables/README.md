# Downloadable Deliverables — Python in Practice 2027

All PDFs in this directory are generated reproducibly directly from repository Markdown sources via:

```bash
python scripts/build-pdfs.py
```

They are also mirrored into `website/public/downloads/` so the event website serves direct one-click downloads.

## Generated PDFs

### Curriculum
- [`curriculum/python-in-practice-2027-detailed-curriculum.pdf`](curriculum/python-in-practice-2027-detailed-curriculum.pdf) — Complete 6-hour syllabus, lesson plans, labs, expected outputs, challenge brief, and rubric (A4, cover + Table of Contents).

### Workbooks, Facilitator Guide & Agenda
- [`workbooks/python-in-practice-2027-participant-workbook.pdf`](workbooks/python-in-practice-2027-participant-workbook.pdf) — Combined workbook across Sessions 1–4 with setup guide and troubleshooting.
- [`workbooks/python-in-practice-2027-facilitator-guide.pdf`](workbooks/python-in-practice-2027-facilitator-guide.pdf) — Mentor handbook, all four instructor guides, rubric, and Code of Conduct reporting procedure.
- [`workbooks/python-in-practice-2027-full-event-agenda.pdf`](workbooks/python-in-practice-2027-full-event-agenda.pdf) — Official day schedule, event overview, contributor status, and Code of Conduct.

### Sponsorship
- [`sponsorship/python-in-practice-2027-sponsorship-prospectus.pdf`](sponsorship/python-in-practice-2027-sponsorship-prospectus.pdf) — Partner prospectus, proposed tiers, planning budget (USD 1,800), agenda, and FAQ.

### Presentation Slide Decks (16:9 Landscape)
- [`slides/session-01-slides.pdf`](slides/session-01-slides.pdf) — Session 1: Python Under the Hood
- [`slides/session-02-slides.pdf`](slides/session-02-slides.pdf) — Session 2: From Code to Production — APIs
- [`slides/session-03-slides.pdf`](slides/session-03-slides.pdf) — Session 3: Python Meets AI
- [`slides/session-04-slides.pdf`](slides/session-04-slides.pdf) — Session 4: The Python Build Challenge

> **Tip:** To export the Marp Markdown slide decks directly with Marp CLI instead of ReportLab, run:
> `npx @marp-team/marp-cli curriculum/session-01/slides.md --pdf -o deliverables/slides/session-01-slides.pdf`
