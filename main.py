import os
from src.extract_text import extract_text
from src.clean_text import clean_text
from src.matcher import extract_skills, calculate_similarity, get_decision
from src.report import save_report

RESUME_FOLDER = "resumes"
JOB_DESCRIPTION_PATH = "data/job_description.txt"

def main():
    with open(JOB_DESCRIPTION_PATH, "r", encoding="utf-8") as file:
        job_description = clean_text(file.read())

    results = []

    for file_name in os.listdir(RESUME_FOLDER):
        file_path = os.path.join(RESUME_FOLDER, file_name)

        if not file_name.lower().endswith((".pdf", ".docx", ".txt")):
            continue

        resume_text = extract_text(file_path)
        cleaned_resume = clean_text(resume_text)

        score = calculate_similarity(job_description, cleaned_resume)
        skills = extract_skills(cleaned_resume)
        decision = get_decision(score)

        results.append({
            "Resume File": file_name,
            "Score": score,
            "Matched Skills": ", ".join(skills),
            "Decision": decision
        })

    if not results:
        print("No resumes found. Add PDF, DOCX, or TXT resumes inside resumes folder.")
        return

    df, output_path = save_report(results)

    print("\nAutomated Resume Screening Results")
    print(df)
    print(f"\nReport saved at: {output_path}")

if __name__ == "__main__":
    main()