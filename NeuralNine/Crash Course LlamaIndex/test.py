from dotenv import load_dotenv

from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

# Load environment variables from the .env file
load_dotenv()


# Configure the embedding model used to convert queries into vector representations.
# The model runs locally through Ollama, with an extended timeout for embedding requests.
Settings.embed_model = OllamaEmbedding(
    model_name="mxbai-embed-large",
    base_url="http://localhost:11434",
    request_timeout=300.0,
)

# Configure the LLM responsible for generating answers based on the retrieved documents.
# Set a low temperature for more consistent responses and define the maximum context window.
Settings.llm = Ollama(
    model="qwen3:1.7b",
    base_url="http://localhost:11434",
    request_timeout=300.0,
    temperature=0.1,
    additional_kwargs={
        "num_ctx": 4096
    }
)


# Load the previously saved vector index from the storage directory.
# StorageContext provides access to the persisted index data,
# allowing us to reuse the existing index without processing the documents again.
storage_context = StorageContext.from_defaults(
    persist_dir="storage"
)

index = load_index_from_storage(storage_context)


# Create a query engine that uses the loaded vector index to retrieve relevant information
# and generate answers using the configured LLM.
query_engine = index.as_query_engine()


# Query the indexed documents and retrieve an answer to the user's question.
# The response is then converted to a string and printed to the console.
response = query_engine.query("What is my favorite fruit?")

print(str(response))