# main.py

import os
import argparse
import pandas as pd
import config
from utils import load_questionnaire
from agent_core import run_agent, get_llm

def main(input_file: str):
    """
    Main function to load a questionnaire, process each question with the agent,
    and save the results to a new file.
    """
    try:
        # --- Initialization ---
        llm = get_llm()
        questionnaire_df = load_questionnaire(input_file)

        # --- Column Setup ---
        question_column = next((col for col in questionnaire_df.columns if "question" in col.lower()), None)
        if not question_column:
            raise ValueError("No column containing 'Question' found in the input file.")
        
        answer_column = 'Response'
        if answer_column not in questionnaire_df.columns:
            questionnaire_df[answer_column] = ""
        questionnaire_df[answer_column] = questionnaire_df[answer_column].astype(object)

        # --- Main Processing Loop ---
        for index, row in questionnaire_df.iterrows():
            question = row[question_column]
            
            if pd.isna(question) or not str(question).strip():
                continue
                
            print("\n" + "="*70)
            print(f"**Processing question {index + 1}/{len(questionnaire_df)}:** {question}")
            print("="*70)
            
            # The agent's full, cited response will be placed in the 'Response' column.
            answer = run_agent(question, llm)
            questionnaire_df.loc[index, answer_column] = answer
            
            print(f"\n---> Agent's final response for Q{index+1} has been recorded.")

        # --- Save Results ---
        base, ext = os.path.splitext(input_file)
        output_file = f"{base}_answered{ext}"
        
        if ext.lower() == '.xlsx':
            questionnaire_df.to_excel(output_file, index=False)
        else:
            questionnaire_df.to_csv(output_file, index=False)

        print("\n" + "="*70)
        print(f"Processing complete. Results saved to: {output_file}")
        print("="*70 + "\n")

    except FileNotFoundError:
        print(f"Error: The input file '{input_file}' was not found.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process a security questionnaire using an autonomous agent.")
    parser.add_argument("input_file", type=str, help="Path to the input questionnaire file (.csv or .xlsx).")
    args = parser.parse_args()
    main(args.input_file)