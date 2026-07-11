"""
Generate Validation Dataset

Purpose:
- Reads student and job datasets.
- Randomly creates student-job pairs.
- Applies rule-based matching.
- Generates validation_matches.csv
  containing ground-truth labels for
  evaluating the matching algorithm.

"""

# Import required libraries
import pandas as pd
import random


# Set random seed for reproducibility
random.seed(42)


# -------------------------------
# Load input datasets
# -------------------------------

# Student information
students = pd.read_csv("data/students.csv")

# Job information
jobs = pd.read_csv("data/jobs.csv")


# List to store generated validation records
records = []


# -------------------------------
# Generate random student-job pairs
# -------------------------------

for _ in range(10000):

    # Select one random student
    student = students.sample(1).iloc[0]

    # Select one random job
    job = jobs.sample(1).iloc[0]

    # Initialize matching score
    score = 0


    # -------------------------------
    # Rule 1: Check CGPA requirement
    # -------------------------------

    if student["cgpa"] >= job["min_cgpa"]:
        score += 1


    # -------------------------------
    # List of supported skills
    # -------------------------------

    skills = [
        "python",
        "java",
        "c",
        "cpp",
        "sql",
        "machine_learning",
        "deep_learning",
        "data_analysis",
        "statistics",
        "power_bi",
        "excel",
        "aws",
        "azure",
        "docker",
        "git",
        "communication",
        "problem_solving"
    ]


    # Variables to count skill matches
    matched = 0
    required = 0


    # -------------------------------
    # Rule 2: Check required skills
    # -------------------------------

    for skill in skills:

        # Check whether the job requires this skill
        if job[f"{skill}_required"] == 1:

            required += 1

            # Student should have proficiency >= 60
            if student[skill] >= 60:
                matched += 1


    # At least 70% required skills must match
    if required > 0 and matched / required >= 0.7:
        score += 1


    # -------------------------------
    # Final match decision
    # -------------------------------

    # Match only if both conditions pass
    is_match = 1 if score == 2 else 0


    # Store validation record
    records.append({

        "student_id": student["student_id"],

        "job_id": job["job_id"],

        "is_match": is_match

    })


# -------------------------------
# Create validation DataFrame
# -------------------------------

validation = pd.DataFrame(records)


# -------------------------------
# Save validation dataset
# -------------------------------

validation.to_csv(
    "data/validation_matches.csv",
    index=False
)


print("validation_matches.csv generated successfully.")