# Agentic Security Questionnaire Automator

This project is an AI-powered agent designed to automate the process of answering security and compliance questionnaires. It moves beyond simple Retrieval-Augmented Generation (RAG) to an "investigator agent" paradigm, where the AI can intelligently discover, navigate, and synthesize information from a knowledge base of policy documents.

This repository chronicles the journey from a basic RAG prototype to a robust, model-agnostic agent capable of handling both multiple small documents and single, monolithic policy manuals, and is optimized to run on local LLMs via LM Studio.

## Features

-   **Agentic Search:** Instead of just finding similar text chunks, the agent uses a suite of tools to perform a true investigation.
-   **Document Navigation:** The agent can read a Table of Contents and navigate directly to specific sections within large documents, dramatically improving accuracy and speed.
-   **Model-Agnostic:** Built on LangChain, the agent can be run with commercial APIs (like OpenRouter, OpenAI, Anthropic) or with local LLMs via LM Studio by changing a single line in the config.
-   **High Performance:** Uses `grep` for lightning-fast content searching on macOS and Linux, with a Python fallback for Windows.
-   **Secure by Design:** Includes a `.gitignore` and `.env.example` structure to prevent accidental exposure of sensitive documents or API keys.

## Project Architecture

```
/security-questionnaire-agent/
|-- knowledge_base/              # <-- Place your source policy documents here (PDF, DOCX, etc.)
|   |-- .gitkeep
|-- questionnaires/              # <-- Place your input questionnaires here (CSV, XLSX)
|   |-- test_questionnaire.csv
|-- .env.example                 # Example environment file for API keys
|-- .gitignore                   # Files and folders to be ignored by Git
|-- config.py                    # Main configuration for models and paths
|-- prepare_environment.py       # Script to process source docs into searchable text
|-- agent_tools.py               # Defines the tools the agent can use (e.g., search, navigate)
|-- agent_core.py                # Contains the agent's prompt, logic, and execution loop
|-- main.py                      # The main entry point to run the application
|-- utils.py                     # Helper functions for file I/O
|-- requirements.txt             # Python dependencies
```

## Setup and Installation

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/your-username/your-repo-name.git
    cd your-repo-name
    ```

2.  **Create a Python Virtual Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
    *(On Windows, use `venv\Scripts\activate`)*

3.  **Install Dependencies:**
    ```bash
    pip install --upgrade -r requirements.txt
    ```

4.  **Set Up Environment Variables:**
    Rename the example file and add your API key.
    ```bash
    mv .env.example .env
    ```
    Now, edit the `.env` file. For local models with LM Studio, the key can be `not-needed`.

## How to Run

1.  **Add Your Documents:** Place your organization's policy documents (PDFs, DOCX files, etc.) into the `knowledge_base/` folder.

2.  **Prepare the Search Environment:** Run the preparation script once. This will convert your documents into clean `.txt` files in a new `searchable_environment/` folder (which is ignored by Git).
    ```bash
    python3 prepare_environment.py
    ```

3.  **Configure the Model:**
    *   **For a local LLM (LM Studio):**
        1.  In LM Studio, download a capable function-calling model (e.g., `Nous-Hermes-2-Llama-3-8B-DPO`).
        2.  Go to the "Local Server" tab and start the server.
        3.  In `config.py`, set your `AI_BASE_URL` to `http://127.0.0.1:1234/v1`.
    *   **For a cloud API (OpenRouter):**
        1.  In `config.py`, set `AI_BASE_URL` to `https://openrouter.ai/api/v1`.
        2.  Set `AGENT_MODEL` to your desired model (e.g., `google/gemini-flash-1.5`).

4.  **Run the Agent:**
    Point the `main.py` script at your questionnaire file.
    ```bash
    python3 main.py questionnaires/test_questionnaire.csv
    ```
    The agent will process the questions and save the results to a new file (e.g., `test_questionnaire_answered.csv`).

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.