"""Module for loading and parsing JSON files.

This module provides utilities to read JSON files and convert them into
Python dictionary objects with error handling for file and parsing errors.
"""

import json
import logging

logger = logging.getLogger(__name__)

def load_json_file(path: str) -> dict[str, object]:
    """This reads and load the JSON file and then return a dictionary.
    Exits with status 1 on FileNotFoundError or json.JSONDecodeError.

    Args:
        path (str): The path to the JSON file.

    Returns:
        dict[str, object]: This is the dictionary representation of the JSON file.
    """
    try:
        with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logger.error(e)
        exit(1)