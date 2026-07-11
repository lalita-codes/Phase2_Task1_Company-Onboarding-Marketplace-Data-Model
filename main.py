"""
Main Module

This module executes the complete
Student–Job Matching pipeline.

"""

# Import required libraries
import os
import pandas as pd

# Import custom modules
from src.logger import setup_logger
from src.exception import CustomException
from src.matcher import StudentJobMatcher
from src.evaluate import ModelEvaluator

# Create logger
logger = setup_logger()


def main():
    """
    Execute the complete pipeline.
    """

    try:

        logger.info("=" * 60)
        logger.info("Student–Job Matching Pipeline Started")
        logger.info("=" * 60)

        # Create output directory
        os.makedirs("outputs", exist_ok=True)

        # Perform matching
        matcher = StudentJobMatcher()

        results = matcher.calculate_match_score()

        results_df = pd.DataFrame(results)

        # Save matching results
        results_df.to_csv(
            "outputs/match_results.csv",
            index=False
        )

        logger.info("Match results saved successfully.")

        # Evaluate model
        evaluator = ModelEvaluator()

        metrics = evaluator.evaluate()

        # Save metrics
        with open(
            "outputs/metrics.txt",
            "w"
        ) as file:

            for key, value in metrics.items():
                file.write(f"{key}: {value}\n")

        logger.info("Evaluation metrics saved successfully.")

        logger.info("=" * 60)
        logger.info("Pipeline Completed Successfully")
        logger.info("=" * 60)

        print("\nPipeline executed successfully.")
        print("Results saved in outputs folder.")

    except Exception as e:

        logger.error(f"Pipeline failed: {e}")

        raise CustomException(e)


if __name__ == "__main__":

    main()