# agent_tools.py (Final Simplified & Robust Version)

import os
import glob
import re
import config
import subprocess
import shlex
import platform
from langchain_core.tools import tool

@tool
def search_content(keywords: list[str]) -> list[str]:
    """
    Searches the content of all files for keywords. Returns a list of FILENAMES that contain ANY of the keywords.
    Always use this tool as your FIRST step to discover which documents are relevant.
    """
    if platform.system() in ["Linux", "Darwin"]:
        try:
            cmd = ['grep', '-l', '-i']
            for k in keywords: cmd.extend(['-e', k])
            files_to_search = glob.glob(os.path.join(config.SEARCH_DIR, '*.txt'))
            if not files_to_search: return []
            cmd.extend(files_to_search)
            result = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if result.returncode == 1: return []
            elif result.returncode > 1: return [f"Error during grep search: {result.stderr}"]
            return [os.path.basename(path) for path in result.stdout.strip().splitlines()]
        except Exception as e: return [f"An unexpected error occurred with grep: {e}"]
    else: # Python fallback for Windows
        matching_files = set()
        try:
            for filename in os.listdir(config.SEARCH_DIR):
                if not filename.endswith(".txt"): continue
                filepath = os.path.join(config.SEARCH_DIR, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read().lower()
                    if any(keyword.lower() in content for keyword in keywords):
                        matching_files.add(filename)
        except Exception as e: return [f"Error during Python content search: {e}"]
        return list(matching_files)

@tool
def search_within_file(filename: str, keywords: list[str]) -> list[str]:
    """
    Searches INSIDE a single, specific file for lines containing given keywords.
    Returns a list of matching lines with surrounding context to help answer the question.
    Use this AFTER you have identified a relevant file with `search_content`.
    """
    filepath = os.path.join(config.SEARCH_DIR, filename)
    if not os.path.exists(filepath): return ["Error: File not found."]
    try:
        # Use grep with -C to get Context lines around the match. This is key.
        cmd = ['grep', '-i', '-E', '-C', '10']
        for k in keywords: cmd.extend(['-e', k])
        cmd.append(filepath)
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if result.returncode == 1: return ["No matching lines found for the given keywords in this file."]
        elif result.returncode > 1: return [f"Error during grep search: {result.stderr}"]
        # Return a generous number of lines to give the model enough context
        return result.stdout.strip().splitlines()[:75]
    except Exception as e: return [f"An error occurred while searching within the file: {e}"]

# This is the final, simplified list of available tools.
available_tools = [
    search_content,
    search_within_file,
]