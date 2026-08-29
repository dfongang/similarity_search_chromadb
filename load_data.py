"""This module write a function to load recipes data from a json file."""

import json

def load_data(filename:str) -> list:
    """Load recipes data from a json file.

    Args:
        filename: relative file path to the json file

    Returns:
        A list of all recipes contained in the json input file.
    """

    try:
        with open(filename) as file:
            data = json.load(file)
            return [f"{k}: {v}" for k,v in data.items()]

    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error in: load_data: {e}")
        return None


#filename = "./data/african_recipes.json"
#data = load_data(filename)
#print(len(data))

