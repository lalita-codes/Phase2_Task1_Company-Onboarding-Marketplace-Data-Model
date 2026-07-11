"""
Data Preprocessing Module

This module preprocesses the student and job datasets.

"""

# Import required libraries
import pandas as pd

# Import custom modules
from src.logger import setup_logger
from src.exception import CustomException
from src.data_loader import DataLoader

# Create logger
logger = setup_logger()


class DataPreprocessor:
    """
    Class for preprocessing student and job datasets.
    """

    def __init__(self):
        """
        Initialize DataLoader.
        """
        self.data_loader = DataLoader()

    def preprocess(self):
        """
        Load and preprocess datasets.

        Returns
        -------
        tuple
            Cleaned students and jobs DataFrames.
        """

        try:

            logger.info("Loading datasets...")

            students_df, jobs_df = self.data_loader.load_data()

            logger.info("Starting preprocessing...")

            # Remove duplicate rows
            students_df.drop_duplicates(inplace=True)
            jobs_df.drop_duplicates(inplace=True)

            # Handle missing values
            students_df.fillna(0, inplace=True)
            jobs_df.fillna(0, inplace=True)

            # Remove extra spaces from column names
            students_df.columns = students_df.columns.str.strip()
            jobs_df.columns = jobs_df.columns.str.strip()

            logger.info("Preprocessing completed successfully.")

            return students_df, jobs_df

        except Exception as e:

            logger.error(f"Error during preprocessing: {e}")

            raise CustomException(e)