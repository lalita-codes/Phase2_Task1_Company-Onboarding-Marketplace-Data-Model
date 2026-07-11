# Feature Space Documentation

## Overview

The Student–Job Matching System compares student profiles with job requirements using a common feature space.

## Student Features

The following student attributes are used during matching:

- CGPA
- Experience
- Python
- Java
- C
- C++
- SQL
- Machine Learning
- Deep Learning
- Data Analysis
- Statistics
- Power BI
- Excel
- AWS
- Azure
- Docker
- Git
- Communication
- Problem Solving

## Job Features

Each job contains:

- Minimum CGPA
- Required Experience
- Required Technical Skills
- Preferred Location
- Job Role

## Matching Logic

Each student's skills are compared with the required job skills.

The final match score is calculated as:

Match Score (%) = (Matched Skills / Required Skills) × 100

Higher match scores indicate better compatibility between the student profile and job requirements.

## Purpose

The common feature space enables consistent comparison between student profiles and job requirements.