# from preprocess import clean_text
# from vectorizer import vectorize
# from similarity import calculate_similarity
# import os

# def read_text(file_path):
#     """Reads text from a file"""
#     with open(file_path, "r", encoding="utf-8") as file:
#         return file.read()

# def main():
#
#     resume_path = "../data/resumes/resume1.txt"
#     job_path = "../data/job_descriptions/job_description1.txt"

#
#     if not os.path.exists(resume_path):
#         print("Resume file not found!")
#         return

#     if not os.path.exists(job_path):
#         print("Job description file not found!")
#         return

#
#     resume_text = read_text(resume_path)
#     job_text = read_text(job_path)

#     # Preprocess text
#     resume_cleaned = clean_text(resume_text)
#     job_cleaned = clean_text(job_text)

#     # Vectorize text
#     vectors = vectorize([resume_cleaned, job_cleaned])

#     # Calculate similarity
#     match_score = calculate_similarity(vectors)

#
#     print("===================================")
#     print("AI Resume Screening Result")
#     print("===================================")
#     print(f"Resume Match Percentage: {match_score * 100:.2f}%")

# if __name__ == "__main__":
#     main()

import os
from preprocess import clean_text
from vectorizer import vectorize
from similarity import calculate_similarity
from skills import extract_skills
from pdf_reader import read_pdf
from ocr_reader import read_scanned_pdf

RESUME_FOLDER = "../data/resumes/"
JOB_PATH = "../data/job_descriptions/job_description1.txt"


def read_text(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def main():
    if not os.path.exists(JOB_PATH):
        print("Job description not found!")
        return

    # Read and clean job description
    job_text = clean_text(read_text(JOB_PATH))

    results = []

    for resume_file in os.listdir(RESUME_FOLDER):
        resume_path = os.path.join(RESUME_FOLDER, resume_file)

        # ---- READ RESUME CORRECTLY ----
        if resume_file.endswith(".pdf"):
            raw_text = read_pdf(resume_path)

            # OCR fallback ONLY for PDFs
            if not raw_text or len(raw_text.strip()) < 50:
                raw_text = read_scanned_pdf(resume_path)
        else:
            raw_text = read_text(resume_path)
        # --------------------------------

        resume_text = clean_text(raw_text)

        # Vectorize resume + JD together
        vectors = vectorize([resume_text, job_text])

        # Calculate similarity
        score = calculate_similarity(vectors)

        # Extract skills
        skills = extract_skills(resume_text)

        results.append((resume_file, score, skills))

    # Sort by match score
    results.sort(key=lambda x: x[1], reverse=True)

    # Display ranking
    print("\n===================================")
    print("Resume Ranking Based on Match Score")
    print("===================================")

    for idx, (resume, score, skills) in enumerate(results, start=1):
        print(f"{idx}. {resume}")
        print(f"   Match Score: {score * 100:.2f}%")
        print(f"   Skills: {skills}\n")


if __name__ == "__main__":
    main()