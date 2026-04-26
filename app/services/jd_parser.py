def normalize_text(text):
    return text.lower().replace(" ", "").replace("-", "").replace(",", "")


def format_skill(skill):
    mapping = {
        "restapi": "REST APIs",
        "machinelearning": "Machine Learning",
        "dataanalysis": "Data Analysis"
    }
    return mapping.get(skill, skill.title())


def extract_skills(text):
    text = normalize_text(text)

    known_skills = [
        "python", "django", "flask", "sql",
        "aws", "docker", "react", "node",
        "machinelearning", "dataanalysis",
        "restapi", "git"
    ]

    found = []

    for skill in known_skills:
        if skill in text:
            found.append(format_skill(skill))

    return list(set(found))