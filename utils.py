# utils.py

import os
import pandas as pd

def load_questionnaire(file_path: str) -> pd.DataFrame:
    """
    Loads questions from a file (CSV or XLSX) into a pandas DataFrame.
    """
    print(f"Loading questionnaire from: {file_path}")
    _, file_extension = os.path.splitext(file_path)
    file_extension = file_extension.lower()

    if file_extension == ".csv":
        return pd.read_csv(file_path)
    elif file_extension == ".xlsx":
        try:
            return pd.read_excel(file_path)
        except ImportError:
            raise ImportError("Package 'openpyxl' is required for .xlsx files. Please run: pip install openpyxl")
    else:
        raise ValueError(f"Unsupported file format: {file_extension}. Please use .csv or .xlsx.")