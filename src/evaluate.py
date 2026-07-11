"""
Evaluation Module

This module evaluates the performance
of the Student–Job Matching System.

"""


# Import required libraries
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


# Import custom modules
from src.logger import setup_logger
from src.exception import CustomException
from src.matcher import StudentJobMatcher


# Create logger
logger = setup_logger()



class ModelEvaluator:
    """
    Class for evaluating the Student-Job
    matching system.
    """


    def __init__(self):
        """
        Initialize StudentJobMatcher.
        """

        self.matcher = StudentJobMatcher()



    def evaluate(self):
        """
        Evaluate matching predictions
        using validation_matches.csv.

        Returns
        -------
        dict
            Evaluation metrics.
        """

        try:

            logger.info(
                "Starting evaluation..."
            )


            # ---------------------------------
            # Get predictions from matcher
            # ---------------------------------

            results = (
                self.matcher.calculate_match_score()
            )


            predictions_df = pd.DataFrame(results)



            # ---------------------------------
            # Load ground truth validation data
            # ---------------------------------

            validation_df = pd.read_csv(
                "data/validation_matches.csv"
            )



            # ---------------------------------
            # Merge predictions and actual labels
            # ---------------------------------

            evaluation_df = predictions_df.merge(
                validation_df,
                on=[
                    "student_id",
                    "job_id"
                ],
                how="inner"
            )



            # Predicted labels
            y_pred = (
                evaluation_df["match_score"] >= 75
            ).astype(int)



            # Actual labels from validation file
            y_true = (
                evaluation_df["is_match"]
                .astype(int)
            )



            # ---------------------------------
            # Calculate evaluation metrics
            # ---------------------------------

            accuracy = accuracy_score(
                y_true,
                y_pred
            )

            precision = precision_score(
                y_true,
                y_pred,
                zero_division=0
            )

            recall = recall_score(
                y_true,
                y_pred,
                zero_division=0
            )

            f1 = f1_score(
                y_true,
                y_pred,
                zero_division=0
            )


            confusion = confusion_matrix(
                y_true,
                y_pred
            )



            logger.info(
                "Evaluation completed successfully."
            )


            return {

                "Accuracy": accuracy,

                "Precision": precision,

                "Recall": recall,

                "F1 Score": f1,

                "Confusion Matrix": confusion.tolist()

            }



        except Exception as e:


            logger.error(
                f"Evaluation failed: {e}"
            )

            raise CustomException(e)