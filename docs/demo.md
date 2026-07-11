# Demo Walkthrough

## Objective

Demonstrate how the Student–Job Matching System recommends suitable jobs for students.

### Step 1

Run the pipeline:

```bash
python main.py
```

This generates:

- match_results.csv
- metrics.txt

---

### Step 2

Start the Flask API:

```bash
python app.py
```

---

### Step 3

Open the following endpoints in a browser:

Home

http://127.0.0.1:5000/

Match Results

http://127.0.0.1:5000/match

Evaluation Metrics

http://127.0.0.1:5000/evaluate

---

## Example Match

Student ID:

S0001

Matched Job:

J001

Reason:

- Python skill satisfies the job requirement.
- SQL skill satisfies the job requirement.
- Machine Learning skill satisfies the job requirement.
- Student CGPA is above the minimum requirement.
- Communication score meets the expected level.

Therefore, the student receives a high match score and is recommended for the job.