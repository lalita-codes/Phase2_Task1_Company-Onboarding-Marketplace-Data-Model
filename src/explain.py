"""
Explainability Module

This module generates explanations
for student-job matching results.

"""

# Import custom modules
from src.logger import setup_logger
from src.exception import CustomException

# Create logger
logger = setup_logger()


class MatchExplainer:
    """
    Class for generating match explanations.
    """

    def __init__(self):
        """
        Initialize MatchExplainer.
        """
        pass

    def generate_explanation(self, student, job):
        """
        Generate explanation for a student-job match.

        Parameters
        ----------
        student : pandas.Series
            Student record.

        job : pandas.Series
            Job record.

        Returns
        -------
        str
            Explanation for the match.
        """

        try:

            logger.info("Generating match explanation...")

            reasons = []

            skill_mapping = {
                "python_required": "python",
                "java_required": "java",
                "c_required": "c",
                "cpp_required": "cpp",
                "sql_required": "sql",
                "machine_learning_required": "machine_learning",
                "deep_learning_required": "deep_learning",
                "data_analysis_required": "data_analysis",
                "statistics_required": "statistics",
                "power_bi_required": "power_bi",
                "excel_required": "excel",
                "aws_required": "aws",
                "azure_required": "azure",
                "docker_required": "docker",
                "git_required": "git",
                "communication_required": "communication",
                "problem_solving_required": "problem_solving"
            }

            # Check required skills
            for job_skill, student_skill in skill_mapping.items():

                if job[job_skill] == 1:

                    if student[student_skill] >= 60:
                        reasons.append(
                            f"{student_skill.replace('_', ' ').title()} requirement satisfied."
                        )
                    else:
                        reasons.append(
                            f"{student_skill.replace('_', ' ').title()} needs improvement."
                        )

            # Check CGPA
            if student["cgpa"] >= job["min_cgpa"]:
                reasons.append("CGPA meets the minimum requirement.")
            else:
                reasons.append("CGPA is below the required minimum.")

            logger.info("Explanation generated successfully.")

            return reasons

        except Exception as e:

            logger.error(f"Explanation generation failed: {e}")

            raise CustomException(e)