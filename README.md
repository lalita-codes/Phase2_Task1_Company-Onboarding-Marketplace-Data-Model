# Student–Job Matching System

## Overview

The Student–Job Matching System is an AI-based application developed as part of the AI/ML Developer Phase 2 Industry Immersion Program. The system matches students with suitable job opportunities by comparing student profiles with job requirements and calculating a match score.

---

## Project Objectives

- Load and preprocess student and job datasets.
- Create a common feature space for matching.
- Calculate student-job match scores.
- Evaluate the matching system.
- Generate explanations for each match.
- Deploy the solution using Flask APIs.

---

## Project Structure

```
Phase2_Task1_Student_Job_Matching/
│
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── report.md
├── docs/
│    ├── feature_space.md      
│    ├── api_contract.md       
│    └── demo.md               
│
├── config/
│   └── config.yaml
│
├── data/
│   ├── students.csv
│   ├── jobs.csv
│   └── validation_matches.csv
│
├── notebooks/
│   └── EDA.ipynb
│
├── outputs/
│   ├── match_results.csv
│   └── metrics.txt
│  
├── logs/
│
└── src/
    ├── __init__.py
    ├── logger.py
    ├── exception.py
    ├── data_loader.py
    ├── preprocess.py
    ├── feature_engineering.py
    ├── matcher.py
    ├── generate_validation.py
    ├── evaluate.py
    └── explain.py
```

---

# Dataset Description

## Student Dataset

- Records: **1000**
- Features: **37**

The dataset contains:

- Student ID
- Student Name
- College
- Degree
- Branch
- Graduation Year
- CGPA
- Experience
- Programming Skills
- Machine Learning Skills
- Communication Score
- Problem Solving Score
- Preferred Location
- Expected Salary
- Availability

## Job Dataset

- Records: **200**
- Features: **29**

The dataset contains:

- Job ID
- Company Name
- Job Role
- Job Location
- Employment Type
- Experience Required
- Minimum CGPA
- Required Technical Skills
- Salary
- Open Positions
- Application Deadline

---

# Workflow

The project follows the following workflow:

1. Data Loading
2. Data Preprocessing
3. Feature Engineering
4. Student–Job Matching
5. Match Score Calculation
6. Model Evaluation
7. Explainability
8. Flask API Deployment

---

---

## Documentation

Additional project documentation is available in the `docs/` folder:
- `feature_space.md` - Feature details and matching logic
- `api_contract.md` - API endpoint specifications
- `demo.md` - Demo and execution instructions

---

# Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- Matplotlib
- Seaborn
- PyYAML

---

# Evaluation Metrics

The matching system reports:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

These metrics help evaluate the effectiveness of the student-job matching process.

---

# Edge Cases Handled

The project handles several practical scenarios, including:

- Missing values
- Duplicate records
- Missing dataset files
- Invalid file paths
- Empty datasets
- Jobs with no required skills
- Students with incomplete skill information
- Custom exception handling
- Execution logging

---

# Outputs Generated

After running the pipeline, the following outputs are generated:

- `outputs/match_results.csv` – Student-job matching results.
- `outputs/metrics.txt` – Evaluation metrics.
- **Execution log files are automatically generated and stored in the `logs/` directory for monitoring, debugging, and tracking the pipeline execution.**

---

# API Endpoints

## Home

```
GET /
```

Returns the API status.

---

## Student–Job Matching

```
GET /match
```

Returns student-job matching results with calculated match scores.

---

## Model Evaluation

```
GET /evaluate
```

Returns the evaluation metrics of the matching system.

---

# How to Run the Project

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Execute the Pipeline

```bash
python main.py
```

## Start the Flask API

```bash
python app.py
```

---