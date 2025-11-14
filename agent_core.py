# agent_core.py (Corrected Syntax)

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, ToolMessage
from pydantic import BaseModel, Field
import config
from agent_tools import available_tools

# --- The prompt text needs to be inside this variable assignment ---
AGENT_SYSTEM_PROMPT = """
**You are a factual Q&A assistant.** Your only source of information is the set of tools you have been given.
You MUST NOT use any external knowledge. Do not make up information or filenames.

**Your goal is to answer the user's question by following this simple process:**

1.  **DISCOVER:** Call the `search_content` tool with keywords from the user's question to find the filename(s) of relevant document(s).
2.  **INVESTIGATE:** Call the `search_within_file` tool, using the filename you just found and more specific keywords, to get the exact text that answers the question. You may need to call this tool several times with different keywords to find the right information. A good keyword is often the section ID from a Table of Contents (e.g., "AC-12").
3.  **ANSWER:** Once you have the specific text from `search_within_file` that answers the question, stop calling tools. Provide your final answer by writing `Final Answer:` followed by the answer and the source filename.

**RULES:**
- You must only call ONE tool per step.
- If you cannot find an answer after several attempts, you must state that the information is not in the documents.

**Available Tools:**
- `search_content(keywords: list[str])`: Finds relevant FILENAMES.
- `search_within_file(filename: str, keywords: list[str])`: Searches for keywords INSIDE a specific file and returns the relevant text snippets.
"""

def get_llm():
    """Initializes and returns the raw Language Model client."""
    if not config.API_KEY:
        # This check might need to be adjusted if you're only using local models
        # For now, it expects a placeholder in the .env file.
        print("Warning: API Key not found in .env file. This is okay for local models.")
    
    # --- Check for your local model URL in config ---    
    return ChatOpenAI(
        base_url=config.AI_BASE_URL,
        model=config.AGENT_MODEL,
        openai_api_key=config.API_KEY,
        temperature=0.0
    )



def run_agent(question: str, llm: ChatOpenAI) -> str:
    """
    Executes the agentic loop using LangChain's core "pipe" syntax for robustness.
    """
    # Bind the tools to the LLM here, inside the function, using the pipe syntax.
    # This creates our "agent" runnable.
    agent_runnable = ChatPromptTemplate.from_messages([
        ("system", AGENT_SYSTEM_PROMPT),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
    ]) | llm.bind_tools(available_tools) # Use bind_tools here which is more stable with pipes

    chat_history = []
    
    for i in range(config.AGENT_MAX_LOOPS):
        print(f"\n--- Agent Step {i + 1} ---")

        # Invoke the agent runnable
        ai_message = agent_runnable.invoke({
            "input": question, 
            "chat_history": chat_history,
        })
        
        # Add the AI's thought process to history
        chat_history.append(ai_message)
        print(f"AI: {ai_message.content}")

        if not ai_message.tool_calls:
            final_answer = ai_message.content.strip()
            if final_answer:
                print(f"\n**Final Answer Found:**\n{final_answer}")
                return final_answer
            else:
                return "Agent stopped without providing a final answer."

        # If tools were called, execute them and append results to history
        tool_map = {tool.name: tool for tool in available_tools}
        for tool_call in ai_message.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            
            print(f"Tool Call: {tool_name}({tool_args})")
            
            try:
                tool_to_call = tool_map[tool_name]
                observation = tool_to_call.invoke(tool_args)
                
                tool_message = ToolMessage(
                    content=str(observation), 
                    tool_call_id=tool_call["id"]
                )
                chat_history.append(tool_message)
                print(f"Observation: {observation}")

            except Exception as e:
                error_message = f"Error executing tool {tool_name}: {e}"
                print(error_message)
                chat_history.append(ToolMessage(content=error_message, tool_call_id=tool_call["id"]))
    
    return "Agent could not reach a final answer within the allowed number of steps."
