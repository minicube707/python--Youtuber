from dotenv import load_dotenv

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

# Load environment variables from the .env file
load_dotenv()

# Configure the embedding model used to convert documents into vector representations.
# The model is hosted locally through Ollama.
Settings.embed_model = OllamaEmbedding(
    model_name="mxbai-embed-large:latest",
    base_url="http://localhost:11434"
)

# Configure the LLM responsible for generating answers based on the retrieved information.
# The model runs locally through Ollama, with an extended timeout for requests.
Settings.llm = Ollama(
    model="qwen3:1.7b",
    base_url="http://localhost:11434",
    request_timeout=120.0
)

# Load all documents from the data directory.
# Each document will be processed and prepared for indexing.
documents = SimpleDirectoryReader("data").load_data()

# Create a vector index from the loaded documents.
# This allows the system to retrieve relevant information using semantic similarity.
index = VectorStoreIndex.from_documents(documents)

# Create a query engine that uses the vector index to retrieve relevant context
# and generate answers using the configured LLM.
query_engine = index.as_query_engine()

# Send questions to the query engine and display the generated answers.
print(query_engine.query("Do I like Linux"))
print(query_engine.query("What is my favorite fruit?"))