from fastapi import FastAPI, Form, File, UploadFile
from typing import List
import json
import os
from fastapi.responses import JSONResponse
from numpy import ndarray
from test import get_cosine_similarity  # Assuming this is your similarity function
from PyPDF2 import PdfReader
from io import BytesIO
from fastapi.middleware.cors import CORSMiddleware
from extractInformation import extractInformation   
from model.skillScore import get_skills_score
from model.softSkillScore import get_soft_skills_score
from model.degreeScore import calculate_degree_score
from model.majorScore import get_education_score
app = FastAPI()
import pandas as pd

# Enable CORS for communication between the frontend and backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Allow your frontend's URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the upload folder for storing files (if needed)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.post("/upload_resume")
async def upload_resume(
    jobTitle: str = Form(...),
    jobDescription: str = Form(...),
    degree: str = Form(...),
    major: str = Form(...),
    experience: str = Form(...),
    skills: str = Form(...),  # Skills will be sent as a JSON string
    softSkills: str = Form(...),
    files: List[UploadFile] = File(...),  # Handling multiple files
):
    try:
        # Parse the skills string as a JSON array
        skills_list = json.loads(skills)
        soft_skills_list = json.loads(softSkills)
    except json.JSONDecodeError:
        return JSONResponse(
            status_code=400,
            content={"error": "Invalid skills format. Ensure it's a valid JSON array."},
        )

    results = {}

    # Process each uploaded file
    for file in files:
        if file.content_type != "application/pdf":
            results[file.filename] = {"error": "File is not a PDF"}
            continue

        try:
            # Read the file bytes
            file_bytes = await file.read()

            # Extract text using PyPDF2
            pdf_reader = PdfReader(BytesIO(file_bytes))
            text = "".join(page.extract_text() for page in pdf_reader.pages)

            # Calculate cosine similarity
            score = get_cosine_similarity(jobDescription, text)

            # Extract information from the resume
            info = extractInformation(text, experience)

            # Convert extracted SKILLS into a format suitable for processing
            df_resume = pd.DataFrame({
                "SKILLS": [", ".join(info["SKILLS"])],
                "SoftSkills": [", ".join(info["SoftSkills"])],
                "major": [", ".join(info["Major"])]
            })

            # Calculate skills score
            skills_score_result = get_skills_score(df_resume, {
                "jobTitle": jobTitle,
                "jobDescription": jobDescription,
                "degree": degree,
                "major": major,
                "experience": experience,
                "skills": ", ".join(skills_list) if skills_list else ""
            })

            soft_skill_score_result = get_soft_skills_score(df_resume, {
                "softSkills": ", ".join(soft_skills_list) if soft_skills_list else ""
            })

            major_score_result = get_education_score(df_resume, {
                "education_major": ", ".join([major]) if major else ""
            })

            # Calculate degree score
            degree_score_result = calculate_degree_score(info["Degree"], degree)

            # Calculate experience score
            exp_score_result = info["Exp_Score"]

            # -------- SAFE CONVERSION OF ALL SCORES TO FLOAT --------
            def safe_float(val):
                """Safely convert numpy array or number to float."""
                if isinstance(val, ndarray):
                    return float(val.flatten()[0]) if val.size > 0 else 0.0
                try:
                    return float(val)
                except (TypeError, ValueError):
                    return 0.0

            skills_score_val = safe_float(skills_score_result)
            soft_skill_score_val = safe_float(soft_skill_score_result)
            degree_score_val = safe_float(degree_score_result)
            major_score_val = safe_float(major_score_result)
            score_val = safe_float(score)
            exp_score_val = safe_float(exp_score_result)

            # Combined skills score (hard skills 80% + soft skills 20%)
            combined_skills_score = skills_score_val * 0.8 + soft_skill_score_val * 0.2

            # Final weighted score
            final_score = (
                combined_skills_score * 0.25 +
                degree_score_val * 0.10 +
                major_score_val * 0.10 +
                score_val * 0.30 +
                exp_score_val * 0.15 +
                soft_skill_score_val * 0.10
            )

            # Print debugging info
            print(f"\n--- Scores for {file.filename} ---")
            print(f"Skills score: {skills_score_val:.3f}")
            print(f"Soft skill score: {soft_skill_score_val:.3f}")
            print(f"Degree score: {degree_score_val:.3f}")
            print(f"Education score: {major_score_val:.3f}")
            print(f"Cosine similarity: {score_val:.3f}")
            print(f"Experience score: {exp_score_val:.3f}")
            print(f"FINAL SCORE: {final_score:.3f}")
            print(f"Extracted info: {info}")

            # Add results for this file
            results[file.filename] = {
                "cosine_similarity_score": round(score_val, 4),
                "skills_score": round(combined_skills_score, 4),
                "degree_score": round(degree_score_val, 4),
                "education_score": round(major_score_val, 4),
                "exp_score": round(exp_score_val, 4),
                "info": info,
                "final_score": round(final_score, 4),
            }

        except Exception as e:
            print(f"Error processing {file.filename}: {str(e)}")
            results[file.filename] = {"error": str(e)}

    # Prepare the response data
    response_data = {
        "jobTitle": jobTitle,
        "jobDescription": jobDescription,
        "degree": degree,
        "major": major,
        "experience": experience,
        "skills": skills_list,
        "results": results,
    }

    return JSONResponse(content=response_data)