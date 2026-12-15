import asyncio
from dotenv import load_dotenv

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import Context
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

# Load environment variables from the .env file
load_dotenv()


# Configure the Ollama embedding model used to convert documents and queries
# into vector representations for semantic search.
embed_model = OllamaEmbedding(
    model_name="mxbai-embed-large",
    base_url="http://localhost:11434",
    request_timeout=300.0
)

# Configure the Ollama LLM responsible for understanding queries,
# deciding which tools to use, and generating responses.
# A low temperature provides more consistent answers, while num_ctx
# defines the maximum context window available to the model.
llm = Ollama(
    model="qwen3:4b",
    base_url="http://localhost:11434",
    request_timeout=300.0,
    temperature=0.1,
    additional_kwargs={
        "num_ctx": 4096
    }
)

# Set the embedding model and LLM as the default models for LlamaIndex.
# This allows different LlamaIndex components to use the same configuration.
Settings.embed_model = embed_model
Settings.llm = llm


# Load documents from the data directory and create a vector index.
# The embedding model converts the documents into vectors so they can be
# retrieved later through semantic similarity search.
documents = SimpleDirectoryReader("data").load_data()
print(f"Documents loaded: {len(documents)}")

index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)

# Persist the vector index to disk so it can be reused without
# having to reload and reprocess all documents every time.
index.storage_context.persist(persist_dir="storage")


# Create a query engine that allows the application to search the vector index
# and generate answers using the configured LLM.
query_engine = index.as_query_engine(llm=llm)


# Define the tools available to the agent.

# This tool provides a predefined personal preference.
# The agent can call it whenever it needs to retrieve the user's favorite colour.
def get_favorite_colour() -> str:
    """Returns the user's favorite colour."""
    return "Cyan"


# This asynchronous tool allows the agent to search the user's personal knowledge database.
# It retrieves relevant information from the vector index based on the provided query.
# The database result is also printed to the console for debugging purposes.
async def get_content_from_database(query: str) -> str:
    """
    Search the user's personal knowledge database.

    Use this tool whenever the user asks about personal
    information, preferences, memories, or facts that are
    not already available through another tool.

    Args:
        query: The information to search for in the database.

    Returns:
        Relevant information found in the user's documents.
    """
    response = await query_engine.aquery(query)

    print("\n--- DATABASE RESULT ---")
    print(response)
    print("-----------------------\n")

    return str(response)


# Initialize the FunctionAgent with the configured LLM and available tools.
# The system prompt defines the agent's behavior and establishes rules
# for retrieving personal information from the database.
agent = FunctionAgent(
    llm=llm,
    tools=[
        get_favorite_colour,
        get_content_from_database
    ],
    system_prompt="""
        You are a helpful assistant with access to tools.

        Rules:
        - You MUST call get_content_from_database when asked
        about personal information that you don't already know.
        - Never ask the user for information before searching
        the database.
        - Use the database results to formulate your answer.
        - Never invent personal information.
    """
)


# Define the asynchronous main function responsible for testing
# the database retrieval system and the agent's ability to use its tools.
async def main():
    # Create a shared conversation context to maintain the interaction history.
    # This allows the agent to use information from previous messages
    # when processing subsequent questions.
    ctx = Context(agent)

    # Perform a direct database query to verify that the vector index
    # can retrieve the requested information independently of the agent.
    print("\n--- DIRECT DATABASE TEST ---")

    result = await query_engine.aquery(
        "What is the user's favorite food?"
    )
    print(result)

    # Ask the agent the same question.
    # The agent should recognize that this is personal information
    # and call get_content_from_database to retrieve the answer.
    response = await agent.run(
        "What is my favorite food?",
        ctx=ctx
    )

    print(response)


# Execute the asynchronous main function when the script is run directly.
if __name__ == "__main__":
    asyncio.run(main())