import asyncio
from dotenv import load_dotenv
import faiss

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, Settings
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import Context
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.vector_stores.faiss import FaissVectorStore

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
# selecting tools, and generating natural language responses.
# The temperature controls response randomness, while num_ctx defines
# the maximum context window available to the model.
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
# These settings are shared across the different components of the application.
Settings.embed_model = embed_model
Settings.llm = llm


# Load documents from the data directory.
# These documents will be converted into embeddings and stored in a FAISS index.
documents = SimpleDirectoryReader("data").load_data()
print(f"Documents loaded: {len(documents)}")


# Automatically determine the embedding dimension by generating an embedding
# from a sample text. FAISS requires this dimension when creating its index.
dimension = len(embed_model.get_text_embedding("test"))
print(f"Embedding dimension: {dimension}")


# Initialize a FAISS index using the L2 (Euclidean) distance metric.
# Wrap the FAISS index in a LlamaIndex-compatible vector store.
# StorageContext connects the vector store to the LlamaIndex storage system.
faiss_index = faiss.IndexFlatL2(dimension)
vector_store = FaissVectorStore(faiss_index=faiss_index)
storage_context = StorageContext.from_defaults(vector_store=vector_store)


# Create the vector index from the loaded documents.
# Each document is converted into an embedding and stored in FAISS,
# allowing the application to retrieve relevant information through similarity search.
index = VectorStoreIndex.from_documents(
    documents,
    storage_context=storage_context,
    embed_model=embed_model
)


# Create a retriever configured to return the five most relevant nodes.
# This provides direct access to the retrieved documents and their similarity scores.
retriever = index.as_retriever(similarity_top_k=5)

nodes = retriever.retrieve("What is my favorite food?")

# Test the FAISS retrieval system by displaying the retrieved results.
# The score indicates the distance between the query embedding and each retrieved node.
# The content shows the actual text extracted from the documents.
print("\n--- FAISS RETRIEVAL TEST ---")

for node in nodes:
    print("Score:", node.score)
    print("Content:", node.text)

print("---------------------------")


# Create a query engine that combines vector retrieval with the LLM.
# Unlike the retriever, the query engine uses the retrieved information
# as context to generate a natural language answer.
query_engine = index.as_query_engine(llm=llm)


# Define the tools available to the agent.

# This tool returns a predefined personal preference.
# The agent can call it whenever it needs to retrieve the user's favorite colour.
def get_favorite_colour() -> str:
    """Returns the user's favorite colour."""
    return "Cyan"


# This asynchronous tool allows the agent to search the personal knowledge database.
# It uses the query engine to retrieve relevant information from the FAISS index
# and returns the result to the agent.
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

    # Display the database response for debugging purposes.
    print("\n--- DATABASE RESULT ---")
    print(response)
    print("-----------------------\n")

    return str(response)


# Initialize the FunctionAgent with the configured LLM and available tools.
# The system prompt defines how the agent should behave and when it must
# search the personal knowledge database before answering.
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


# Define an asynchronous function to test the query engine independently.
# This verifies that the database can retrieve the requested information
# before involving the agent or its tool-calling mechanism.
async def test_database():
    result = await query_engine.aquery("What is the user's favorite food?")

    print("\n--- QUERY ENGINE TEST ---")
    print(result)
    print("-------------------------")


# Main asynchronous function responsible for running the database test
# and then testing the agent's ability to use its tools.
async def main():

    # First, test whether the query engine can retrieve the requested information.
    await test_database()

    # Create a shared conversation context to maintain the interaction history.
    ctx = Context(agent)

    # Ask the agent a question about personal information.
    # The agent should recognize that it needs to search the database
    # and call get_content_from_database to retrieve the answer.
    response = await agent.run(
        "What is my favorite food?",
        ctx=ctx
    )

    print(response)


# Execute the asynchronous main function when the script is run directly.
if __name__ == "__main__":
    asyncio.run(main())