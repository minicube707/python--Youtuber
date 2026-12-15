import asyncio
from dotenv import load_dotenv

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.ollama import Ollama

# Load environment variables from the .env file
load_dotenv()


# Define a function that the agent can use as a tool.
# The function returns the user's favorite colour.
def get_favorite_colour() -> str:
    """Returns the user's favorite colour."""
    return "Cyan"


# Initialize the agent with a local Ollama LLM.
# The function is provided as a tool, allowing the agent to call it when needed.
# The system prompt defines the agent's general behavior.
agent = FunctionAgent(
    llm=Ollama(
        model="qwen3:1.7b",
        base_url="http://localhost:11434",
        request_timeout=120.0,
    ),
    tools=[get_favorite_colour],
    system_prompt="You are a helpful assistant."
)


# Define the asynchronous function responsible for running the agent.
# The agent processes the user's question, decides whether to call the available tool,
# and returns a response based on the information it receives.
async def main():
    response = await agent.run("What is my favorite colour?")
    print(response)


# Execute the asynchronous main function when the script is run directly.
if __name__ == "__main__":
    asyncio.run(main())