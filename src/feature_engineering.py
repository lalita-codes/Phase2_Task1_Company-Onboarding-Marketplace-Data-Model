"""
Feature Engineering Module

This module extracts and prepares the
student and job feature space for matching.

"""

# Import custom modules
from src.logger import setup_logger
from src.exception import CustomException
from src.preprocess import DataPreprocessor

# Create logger
logger = setup_logger()


class FeatureEngineering:
    """
    Class for creating the student-job feature space.
    """

    def __init__(self):
        """
        Initialize DataPreprocessor.
        """
        self.preprocessor = DataPreprocessor()

        # Common skill columns
        self.skill_columns = [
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

    def create_feature_space(self):
        """
        Create student and job feature space.

        Returns
        -------
        tuple
            Student features,
            Job features,
            Student dataframe,
            Job dataframe
        """

        try:

            logger.info("Creating feature space...")

            students_df, jobs_df = self.preprocessor.preprocess()

            # Student feature matrix
            student_features = students_df[self.skill_columns].copy()

            # Job feature matrix
            job_columns = [skill + "_required" for skill in self.skill_columns]

            job_features = jobs_df[job_columns].copy()

            logger.info("Feature space created successfully.")

            return (
                student_features,
                job_features,
                students_df,
                jobs_df
            )

        except Exception as e:

            logger.error(f"Feature engineering failed: {e}")

            raise CustomException(e)