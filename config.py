# config.py

import os
from dotenv import load_dotenv

load_dotenv()

# --- Environment Configuration ---
# The directory containing your original source documents (PDFs, DOCX, etc.)
SOURCE_DIR = "knowledge_base"

# The directory where clean, searchable text files will be stored.
SEARCH_DIR = "searchable_environment"

# --- LLM Configuration ---
# For OpenRouter: The model to use for the agent's reasoning . 
# Other options at https://openrouter.ai/models?max_price=0
#
API_KEY = os.getenv("OPENROUTER_API_KEY")
AGENT_MODEL = "x-ai/grok-4-fast"
#AGENT_MODEL = "nvidia/nemotron-nano-9b-v2:free"
AI_BASE_URL = "https://openrouter.ai/api/v1"
#
# For LM Studio
#AGENT_MODEL = "not-needed" #deepseek-r1-distill-qwen-7b
#AI_BASE_URL = "http://127.0.0.1:1234/v1"
#API_KEY = "not-needed"


# --- Agent Configuration ---
# The maximum number of steps the agent can take before stopping.
# This prevents infinite loops and excessive API usage.
AGENT_MAX_LOOPS = 15