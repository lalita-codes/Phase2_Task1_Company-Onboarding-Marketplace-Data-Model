"""
Matcher Module

This module performs student-job matching
using a baseline skill matching approach.

"""

# Import custom modules
from src.logger import setup_logger
from src.exception import CustomException
from src.feature_engineering import FeatureEngineering

# Create logger
logger = setup_logger()


class StudentJobMatcher:
    """
    Class for matching students with jobs.
    """

    def __init__(self):
        """
        Initialize Feature Engineering class.
        """
        self.feature_engineering = FeatureEngineering()

    def calculate_match_score(self):
        """
        Calculate match score between students and jobs.

        Returns
        -------
        list
            Matching results.
        """

        try:

            logger.info("Starting student-job matching...")

            (
                student_features,
                job_features,
                students_df,
                jobs_df
            ) = self.feature_engineering.create_feature_space()

            results = []

            # Compare every student with every job
            for student_index, student in student_features.iterrows():

                for job_index, job in job_features.iterrows():

                    matched_skills = (
                        (student > 60) &
                        (job == 1)
                    ).sum()

                    total_required = job.sum()

                    if total_required == 0:
                        score = 0
                    else:
                        score = round(
                            (matched_skills / total_required) * 100,
                            2
                        )

                    results.append({
                        "student_id":
                            students_df.loc[student_index, "student_id"],

                        "student_name":
                            students_df.loc[student_index, "student_name"],

                        "job_id":
                            jobs_df.loc[job_index, "job_id"],

                        "company":
                            jobs_df.loc[job_index, "company_name"],

                        "job_role":
                            jobs_df.loc[job_index, "job_role"],

                        "match_score":
                            score
                    })

            logger.info("Matching completed successfully.")

            return results

        except Exception as e:

            logger.error(f"Matching failed: {e}")

            raise CustomException(e)