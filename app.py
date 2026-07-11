"""
Flask Application

This module provides API endpoints
for the Student–Job Matching System.

"""

# Import required libraries
from flask import Flask, jsonify

# Import custom modules
from src.matcher import StudentJobMatcher
from src.evaluate import ModelEvaluator

# Create Flask application
app = Flask(__name__)

print(__name__)
print("App started")

# Create objects
matcher = StudentJobMatcher()
evaluator = ModelEvaluator()


@app.route("/")
def home():
    """
    Home route.
    """
    return jsonify({
        "message": "Student–Job Matching System API is running."
    })


@app.route("/match", methods=["GET"])
def match_students():
    """
    Generate student-job matching results.
    """

    try:

        results = matcher.calculate_match_score()

        # Return top 20 matches
        return jsonify(results[:20])

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route("/evaluate", methods=["GET"])
def evaluate_model():
    """
    Evaluate matching model.
    """

    try:

        metrics = evaluator.evaluate()

        return jsonify(metrics)

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )