import asyncio
from dotenv import load_dotenv

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import Context
from llama_index.llms.ollama import Ollama

# Load environment variables from the .env file
load_dotenv()


# Define a function that the agent can use as a tool.
# It returns the user's favorite colour when called by the agent.
def get_favorite_colour() -> str:
    """Returns the user's favorite colour."""
    return "Cyan"


# Initialize the agent with a locally hosted Ollama LLM.
# Configure the model's generation parameters, including temperature and context window size.
# The function is registered as a tool that the agent can call when needed.
agent = FunctionAgent(
    llm=Ollama(
        model="qwen3:4b",
        base_url="http://localhost:11434",
        request_timeout=120.0,
        temperature=0.1,
        additional_kwargs={
            "num_ctx": 4096 
        }
    ),
    tools=[get_favorite_colour],
    system_prompt="You are a helpful assistant."
)


# Define the asynchronous function responsible for running the conversation.
async def main():
    # Create a shared conversation context to store the interaction history.
    # This allows the agent to use information from previous messages in later queries.
    ctx = Context(agent)

    # First interaction: ask the agent for the user's favorite colour.
    # The agent can call the get_favorite_colour tool to retrieve this information.
    response = await agent.run(
        "What is my favorite colour?",
        ctx=ctx
    )
    print(response)

    # Second interaction: ask a follow-up question using the same context.
    # The agent can refer to the previous conversation to understand what "this" means.
    response = await agent.run(
        "Is my favorite colour a common favorite colour among people?",
        ctx=ctx
    )
    print(response)


# Run the asynchronous main function when the script is executed directly.
if __name__ == "__main__":
    asyncio.run(main())