"""
Data Loader Module

This module loads the student and job datasets
for the Student–Job Matching System.

"""

# Import required libraries
import os
import pandas as pd

# Import custom logger and exception
from src.logger import setup_logger
from src.exception import CustomException

# Create logger object
logger = setup_logger()


class DataLoader:
    """
    Class for loading student and job datasets.
    """

    def __init__(
        self,
        students_path="data/students.csv",
        jobs_path="data/jobs.csv"
    ):
        """
        Initialize dataset paths.

        Parameters
        ----------
        students_path : str
            Path to the student dataset.

        jobs_path : str
            Path to the job dataset.
        """

        self.students_path = students_path
        self.jobs_path = jobs_path

    def load_data(self):
        """
        Load student and job datasets.

        Returns
        -------
        tuple
            Students DataFrame and Jobs DataFrame.
        """

        try:

            # Load student dataset
            logger.info("Loading student dataset...")

            # Check whether student dataset exists
            if not os.path.exists(self.students_path):
                raise FileNotFoundError(
                    f"Student dataset not found: {self.students_path}"
                )

            # Read student CSV file
            students_df = pd.read_csv(self.students_path)

            logger.info(
                f"Student dataset loaded successfully. Shape: {students_df.shape}"
            )

            # Load job dataset
            logger.info("Loading job dataset...")

            # Check whether job dataset exists
            if not os.path.exists(self.jobs_path):
                raise FileNotFoundError(
                    f"Job dataset not found: {self.jobs_path}"
                )

            # Read job CSV file
            jobs_df = pd.read_csv(self.jobs_path)

            logger.info(
                f"Job dataset loaded successfully. Shape: {jobs_df.shape}"
            )

            # Return both datasets
            return students_df, jobs_df

        except Exception as e:

            logger.error("Error occurred while loading datasets.")

            raise CustomException(e)