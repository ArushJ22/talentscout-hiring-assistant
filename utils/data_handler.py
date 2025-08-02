"""
Utility functions for handling candidate data and answers.
Simulated storage for demo purposes. Data is stored locally in JSON format.
"""

import json
import os

def save_candidate_data(candidate_info, tech_stack, answers, filename="candidate_data.json"):
    """
    Save candidate information, tech stack, and answers to a local JSON file.
    Args:
        candidate_info (dict): Candidate details
        tech_stack (str): Tech stack string
        answers (list): List of answers to technical questions
        filename (str): File to save data
    Returns:
        bool: True if saved successfully
    """
    data = {
        "candidate_info": candidate_info,
        "tech_stack": tech_stack,
        "answers": answers
    }
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    return True

def load_candidate_data(filename="candidate_data.json"):
    """
    Load candidate data from local JSON file.
    Args:
        filename (str): File to load data from
    Returns:
        dict or None: Loaded data or None if file does not exist
    """
    if not os.path.exists(filename):
        return None
    with open(filename, "r") as f:
        return json.load(f)
