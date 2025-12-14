SKILL_SET = [
    "python",
    "java",
    "machine learning",
    "sql",
    "data preprocessing",
    "data analysis",
    "scikit learn",
    "spring boot",
    "mysql"
]


def extract_skills(text):
    """
    Extracts skills from text based on predefined skill set
    """
    found_skills = []

    for skill in SKILL_SET:
        if skill in text:
            found_skills.append(skill.title())

    return list(set(found_skills))