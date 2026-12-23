from __future__ import annotations
import re
from dataclasses import dataclass

SKILLS = [
    "java","python","c++","javascript","typescript","html","css","bootstrap",
    "tailwind css","react","next.js","node.js","spring boot","django","flask",
    "sql","mysql","postgresql","mongodb","firebase","git","github","docker",
    "aws","rest api","android","kotlin","machine learning","ai agents",
    "agentic ai","mcp","n8n","cyber security","wordpress","data structures",
    "algorithms","oop","testing","linux",
]
ALIASES = {"js":"javascript","ts":"typescript","ml":"machine learning","rest":"rest api","tailwind":"tailwind css"}

@dataclass(frozen=True)
class MatchResult:
    score: int
    matched: tuple[str, ...]
    missing: tuple[str, ...]
    suggestions: tuple[str, ...]

def _find_skills(text: str) -> set[str]:
    low = " " + re.sub(r"[^a-z0-9+#. ]", " ", text.lower()) + " "
    found = {s for s in SKILLS if f" {s} " in low or f" {s}." in low}
    for alias, skill in ALIASES.items():
        if re.search(rf"\b{re.escape(alias)}\b", low):
            found.add(skill)
    return found

def match(resume: str, job_description: str) -> MatchResult:
    resume_skills, job_skills = _find_skills(resume), _find_skills(job_description)
    if not job_skills:
        return MatchResult(0, (), (), ("No known skills found in the job description.",))
    matched = tuple(sorted(resume_skills & job_skills))
    missing = tuple(sorted(job_skills - resume_skills))
    score = round(100 * len(matched) / len(job_skills))
    suggestions = tuple(
        f"Add a real project or experience showing '{s}' — do not just list it."
        for s in missing[:5]
    ) or ("Strong match. Tailor your top project bullets to this role.",)
    return MatchResult(score, matched, missing, suggestions)

def render_markdown(result: MatchResult) -> str:
    lines = [f"# Resume Match: {result.score}%", "", "## Matched skills"]
    lines += [f"- {s}" for s in result.matched] or ["- None"]
    lines += ["", "## Missing skills"] + ([f"- {s}" for s in result.missing] or ["- None"])
    lines += ["", "## Suggestions"] + [f"- {s}" for s in result.suggestions]
    return "\n".join(lines) + "\n"
