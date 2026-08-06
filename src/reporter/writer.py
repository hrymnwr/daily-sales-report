"""Writer module for generating CSV sales reports.

This module provides the Writer class which constructs a dated
CSV report filename and writes a list of dictionaries to an
output CSV file. It ensures the output directory exists,
logs progress, and handles empty data gracefully.
"""

import csv
import logging
import datetime
import os

logger = logging.getLogger(__name__)

class Writer:
    def __init__(self, file: str, data: dict[str, object]) -> None:
        """Initialize the Writer with a file path and data dictionary.
        
        Args:
            file (str): The file path for the report.
            data (dict[str, object]): The data dictionary to be written.
        """
        self.file = file
        self.data = data

    def build_report_name(self) -> str:
        """This builds the report name based on the report type and current date.

        Returns:
            str: The constructed report name.
        """
        today = datetime.date.today()
        file_name = self.file.split('.')[0]  # Extract the file name from the path
        return f"{file_name}_{today.strftime('%Y-%m-%d')}.csv"

    def write_report(self, data: list[dict[str, object]]) -> None:
        """This writes the report data to a CSV file.

        Args:
            data (list[dict[str, object]]): The data to write to the CSV file.
        """

        ## Build the report name and ensure the output directory exists
        file_name = self.build_report_name()
        full_path = f"./output/{file_name}"

        # Ensure the output directory exists
        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        # Write the data to the CSV file
        logger.info(f"Writing report to {file_name}...")
        with open(full_path, mode='w', newline='', encoding='utf-8') as csv_file:
            if not data:
                logger.warning("No data to write.")
                return

            # Get the headers from the first dictionary in the list
            headers = data[0].keys()

            writer = csv.DictWriter(csv_file, fieldnames=headers)

            writer.writeheader() # Writes the column names
            writer.writerows(data) # Writes the data rows
        logger.info(f"Report written to {file_name} successfully.")