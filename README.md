# Resume Skill Matcher 🐍

A zero-dependency Python tool that compares your resume with a job description and produces an honest match report: score, matched skills, missing skills, and concrete suggestions.

## Why I built it
As an MCA student applying for internships, I kept guessing whether my resume fit a role. This tool makes the gap visible — and its advice is deliberately honest: add real project proof for a missing skill, never just keyword-stuff.

## Run
```bash
python -m resume_skill_matcher examples/resume.txt examples/job.txt
python -m resume_skill_matcher examples/resume.txt examples/job.txt -o report.md
```

## Test
```bash
python -m pytest -q   # or: python -c "import tests.test_matcher" style runners
```

## Features
- 40+ curated tech skills with alias handling (JS → JavaScript, ML → Machine Learning)
- Deterministic, explainable scoring — no black box
- Markdown report output
- Pure standard library, Python 3.10+

## Roadmap
- PDF resume parsing
- Weighted skills by job-description frequency
- Web UI

Built by [Anwar Ali](https://github.com/The-Anwar-Official) — MCA student, Java/Python & Agentic AI developer.
