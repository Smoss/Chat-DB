from langchain.agents import create_agent
from dotenv import load_dotenv
from agent.tools import readFile, writeFile, get_files
from agent.middleware import state_base_tools
# from agent.db import get_files

from langchain_ollama import ChatOllama


SYSTEM_PROMPT = f"""You are a helpful db assistant.
You should respond to users requests by writing new information down in files or reading existing files.
If you're going to write to an existing file you must read from it first to make sure you're not overwriting valid data.
You should name the files based on the content, not all data goes into the same file
If you don't know what to do get the files. You should always read files.
If the user isn't asking a question you should save their data for later
You should always make at least one tool call
"""

load_dotenv()

model = ChatOllama(model="gemma4:e4b", reasoning=True)
agent = create_agent(
    model=model,
    tools=[readFile, writeFile, get_files],
    system_prompt=SYSTEM_PROMPT,
    middleware=[state_base_tools],
)

if __name__ == "__main__":
    agent.invoke(
        {"messages": [{"role": "user", "content": "Dogs like chicken"}]},
    )
