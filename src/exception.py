"""
Custom Exception Module

This module defines custom exceptions
for the Student–Job Matching System.

"""

# Import required library
import sys


class CustomException(Exception):
    """
    Custom Exception Class.
    """

    def __init__(self, error_message):
        """
        Initialize custom exception.

        Parameters
        ----------
        error_message : Exception
            Original exception message.
        """

        _, _, exc_tb = sys.exc_info()

        if exc_tb is not None:
            self.error_message = (
                f"Error: {error_message} | "
                f"Line: {exc_tb.tb_lineno}"
            )
        else:
            self.error_message = f"Error: {error_message}"

        super().__init__(self.error_message)

    def __str__(self):
        """
        Return formatted exception message.
        """
        return self.error_message