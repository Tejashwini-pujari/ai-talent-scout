from fastapi import APIRouter
from app.services.jd_parser import extract_skills, normalize_text
from app.services.scoring import calculate_final_score
import json

router = APIRouter()

@router.get("/")
def home():
    return {"message": "AI Talent Scout Running 🚀"}


@router.post("/analyze")
def analyze(data: dict):
    jd_text = data["description"]

    # Extract JD skills
    jd_skills = extract_skills(jd_text)

    candidates = []

    # ✅ If resumes uploaded
    if data.get("resumes"):
        for i, resume_text in enumerate(data["resumes"]):
            candidate_skills = extract_skills(resume_text)

            candidates.append({
                "name": f"Candidate_{i+1}",
                "skills": candidate_skills
            })

    # ✅ Else fallback JSON
    else:
        with open("app/data/candidates.json", "r") as f:
            raw_candidates = json.load(f)

        for c in raw_candidates:
            skills = extract_skills(normalize_text(c["skills"]))
            candidates.append({
                "name": c["name"],
                "skills": skills
            })

    results = []

    for candidate in candidates:
        name = candidate["name"]
        candidate_skills = candidate["skills"]

        matched = list(set(candidate_skills) & set(jd_skills))
        missing = list(set(jd_skills) - set(candidate_skills))

        match_score = (len(matched) / len(jd_skills)) * 100 if jd_skills else 0

        # Simulated conversation
        conversation = [
            {"AI": "Are you open to new opportunities?"},
            {"Candidate": "Yes, I am interested"},
            {"AI": "What is your expected salary?"},
            {"Candidate": "5 LPA"},
            {"AI": "Are you available to join immediately?"},
            {"Candidate": "Yes"}
        ]

        # Interest scoring
        interest_score = 0
        responses = " ".join([list(x.values())[0] for x in conversation]).lower()

        if "yes" in responses:
            interest_score += 40
        if "immediately" in responses:
            interest_score += 30
        if "lpa" in responses:
            interest_score += 20

        interest_score = min(interest_score, 100)

        final_score = calculate_final_score(match_score, interest_score)

        results.append({
            "name": name,
            "match_score": round(match_score, 2),
            "interest_score": interest_score,
            "final_score": final_score,
            "matched": matched,
            "missing": missing
        })

    # 🔥 Ranking
    results = sorted(results, key=lambda x: x["final_score"], reverse=True)

    return {"ranked_candidates": results}