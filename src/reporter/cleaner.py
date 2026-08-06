"""Clean and normalize sales report data.

This module provides utilities for building store and transaction indexes,
resolving missing fields, and normalizing revenue and transaction values.
"""

import re

def build_store_index(stores: dict[str, object]) -> dict[str, dict[str, object]]:
    """This function builds an index of stores based on their shop_id.

    Args:
        stores (dict[str, object]): A list of store dictionaries.

    Returns:
        dict[str, dict[str, object]]: A dictionary where the keys are shop_id and the values are the corresponding store dictionaries.
    """
    return {store["shop_id"]: store for store in stores} 

def get_store(store_index: dict[str, dict[str, object]], shop_id: str):
    """This function retrieves the store information based on the provided shop_id.

    Args:
        store_index (dict[str, dict[str, object]]): The index of stores built by the build_store_index function.
        shop_id (str): The shop_id of the store to retrieve.

    Returns:
        dict[str, object]: A dictionary containing the store information.
    """
    try:
        return (store_index[shop_id]['name'], store_index[shop_id]['city']) 
    except KeyError:
        return ('N/A', 'N/A')  # Return a tuple with 'N/A' for both name and address if shop_id is not found

def resolve_field(data: dict[str, object]) -> dict[str, object]:
    """This function resolves empty or None fields in the provided data by replacing them with 'N/A'.

    Args:
        data (dict[str, object]): A dictionary containing the data to resolve.

    Returns:
        dict[str, object]: A dictionary with the resolved fields.
    """

    for row in data:
        for key, value in row.items():
            if value == '' or value is None:
                row[key] = 'N/A'
    return data

def clean_revenue(data: dict[str, object]) -> dict[str, object]:
    """This function cleans the revenue field in the provided data by converting it to a float.

    Args:
        data (dict[str, object]): A dictionary containing the data to clean.
    
    Returns:
        dict[str, object]: A dictionary with the cleaned revenue field.
    """

    match_string = r"\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+"

    for row in data:
        match = re.search(match_string, row['revenue']) 
        if match:
            row['revenue'] = float(match.group().replace(',', '')) 

        if row['revenue'] == '' or row['revenue'] is None: 
            row['revenue'] = 0.0 

        if row['revenue'] == 'N/A': 
            row['revenue'] = 0.0 

    return data

def clean_transactions(data: dict[str, object]) -> dict[str, object]:
    """This function cleans the transactions field in the provided data by converting it to an integer.

    Args:
        data (dict[str, object]): A dictionary containing the data to clean.    

    Returns:
        dict[str, object]: A dictionary with the cleaned transactions field.
    """

    for row in data:
        try:
            if row['transactions'] == '' or row['transactions'] is None: 
                row['transactions'] = 0 

            if row['transactions'] == 'N/A': 
                row['transactions'] = 0 

            try:
                row['transactions'] = int(row['transactions']) 
            except ValueError:
                row['transactions'] = 0
        except KeyError:
            row['transactions'] = 0

    return data