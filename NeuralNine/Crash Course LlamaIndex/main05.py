import asyncio
from dotenv import load_dotenv

from llama_index.core.prompts import RichPromptTemplate
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader


# Load environment variables from the .env file
load_dotenv()


# Configure the Ollama embedding model used to convert documents and queries
# into vector representations for semantic search.
embed_model = OllamaEmbedding(
    model_name="mxbai-embed-large",
    base_url="http://localhost:11434",
    request_timeout=300.0
)

# Configure the Ollama LLM responsible for generating answers based on the retrieved context.
# Set a low temperature for more consistent responses and define the maximum context window.
llm = Ollama(
    model="qwen3:4b",
    base_url="http://localhost:11434",
    request_timeout=300.0,
    temperature=0.1,
    additional_kwargs={
        "num_ctx": 4096
    }
)


# Load documents from the data directory and create a vector index.
# Each document is converted into an embedding, allowing the system
# to retrieve relevant information through semantic similarity search.
documents = SimpleDirectoryReader("data").load_data()
print(f"Documents loaded: {len(documents)}")

index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)


# Define a custom prompt template that controls how the LLM generates its answers.
# The template separates the retrieved context from the user's question,
# helping the model understand which information it should use to formulate its response.
template = """
You are a personal assistant.

Answer the question using the context below.

-------------------------
CONTEXT:
{{context_str}}
-------------------------

QUESTION:
{{query_str}}

Answer:
"""


# Create a retriever that searches the vector index and returns the three most relevant nodes.
# This allows us to inspect the retrieved information before passing it to the LLM.
retriever = index.as_retriever(
    similarity_top_k=3
)

nodes = retriever.retrieve("What is my favorite food?")

# Display the retrieved documents to verify which information
# the semantic search considers relevant to the user's question.
print("\n--- RETRIEVED CONTEXT ---")

for node in nodes:
    print(node.text)


# Convert the custom prompt string into a RichPromptTemplate.
# This makes the template compatible with LlamaIndex's prompt formatting system.
qa_template = RichPromptTemplate(template)


# Create a query engine that combines semantic retrieval with LLM generation.
# The three most relevant nodes are inserted into the custom prompt as context,
# allowing the LLM to generate an answer based on the retrieved documents.
query_engine = index.as_query_engine(
    llm=llm,
    similarity_top_k=3,
    text_qa_template=qa_template
)


# Define the asynchronous main function responsible for querying the database.
# The query engine retrieves relevant information, inserts it into the custom prompt,
# and uses the LLM to generate the final response.
async def main():

    response = await query_engine.aquery("What is my favorite food?")
    print(response)


# Execute the asynchronous main function when the script is run directly.
if __name__ == "__main__":
    asyncio.run(main())