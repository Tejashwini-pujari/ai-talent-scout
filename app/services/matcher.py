import json

def load_candidates():
    with open("app/data/candidates.json") as f:
        return json.load(f)

def match_candidates(jd_skills):
    candidates = load_candidates()
    
    results = []
    
    for c in candidates:
        matched = list(set(c["skills"]) & set(jd_skills))
        score = (len(matched) / len(jd_skills)) * 100 if jd_skills else 0
        
        explanation = {
            "matched": matched,
            "missing": list(set(jd_skills) - set(c["skills"]))
        }
        
        results.append({
            "name": c["name"],
            "match_score": round(score, 2),
            "explanation": explanation
        })
    
    return results