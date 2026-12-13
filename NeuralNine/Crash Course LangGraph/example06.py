import os
import uuid
from typing import TypedDict, Annotated, Literal
from dotenv import load_dotenv
import subprocess

from pydantic import BaseModel, Field

from langchain.chat_models import init_chat_model
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


# ====================================
#        Environment and LLM Setup
# ====================================

# Load environment variables into the application
load_dotenv()

# Initialize the language model using Ollama and the Gemma4 E4B model
llm = init_chat_model("ollama:gemma4:e4b")


# ====================================
#        Knowledge Base Setup
# ====================================

# Define a collection of text documents containing information
# that will be used by the RAG agent to answer knowledge-related questions
KNOWLEDGE = [
    "NeuralNine is a Youtube channel focused on programming, AI and software engineering tutorials.",
    "LangGraph is a library for building stateful, multi-agent applications on top of LangChain",
    "A StateGraph in LangGraph defines nodes and edges that operate on a shared typed state.",
    "Checkpointers like InMemorySaver left LangGraph persist conversation state across invocations using a thread_id.",
    "RAG (Retrieval-Augmented Generation) combines a retriever over a knowledge base with an LLM to ground answers in source documents."
]

# Initialize an in-memory vector store using Ollama embeddings
# The embedding model converts text into numerical vectors
# that can be compared to find semantically similar documents
vector_store = InMemoryVectorStore(
    OllamaEmbeddings(model="mxbai-embed-large:latest")
)

# Convert each knowledge text into a Document object
# and store the documents in the vector database
vector_store.add_documents(
    [Document(page_content=text) for text in KNOWLEDGE]
)


# ====================================
#        Intent Classification
# ====================================

# Define a Pydantic model describing the expected output
# of the intent classification process
class IntentClassifier(BaseModel):

    # Restrict the classifier output to three possible categories:
    # chat, knowledge or code
    message_intent: Literal['chat', 'knowledge', 'code'] = Field(
        ...,
        description="Classify whether the user wants to just chat, ask for knowledge or change code in project."
    )


# ====================================
#          Graph State
# ====================================

# Define the custom state shared between all nodes in the graph
class State(TypedDict):

    # Store conversation messages and use add_messages to append new messages
    # instead of replacing the existing conversation history
    messages: Annotated[list, add_messages]

    # Store the intent predicted by the classifier
    message_intent: str | None

    # Store the name of the next node to execute
    # This field allows dynamic routing after human approval
    next_node: str | None


# ====================================
#        Intent Classifier Node
# ====================================

# Analyze the latest user message and determine which agent should handle it
def Classify_intent(state: State):

    # Configure the LLM to return structured output matching the IntentClassifier schema
    structured_llm = llm.with_structured_output(IntentClassifier)

    # Send classification instructions and the latest user message to the LLM
    result = structured_llm.invoke([
        {
            'role': 'system',
            'content': """
                You are an intent classifier for a coding assistant.

                You MUST classify the user's intention into exactly one category:

                1. chat:
                - Greetings
                - Casual conversations
                - General discussions
                - Questions unrelated to project modifications

                2. knowledge:
                - Questions asking for explanations
                - Technical questions
                - Questions about programming concepts
                - Questions about LangGraph, LangChain, Python, etc.

                3. code:
                - Creating files
                - Editing files
                - Deleting files
                - Modifying existing code
                - Adding content to README.md
                - Updating documentation
                - Refactoring code
                - Fixing bugs
                - Any request to perform an action on the project.

                Never return just the category.
                Always return the JSON object.
            """
        },
        {
            'role': 'user',
            'content': state['messages'][-1].content
        }
    ])

    # Display the detected intent in the terminal for debugging purposes
    print("DETECTED INTENT:", result.message_intent)

    # Update the graph state with the predicted intent
    return {'message_intent': result.message_intent}


# ====================================
#       Human Approval Node
# ====================================

# Ask the user for permission before executing a coding request
def accept_coding(state: State):

    # Extract the latest user request that will be passed to Claude Code
    user_prompt = state['messages'][-1].content

    # Pause graph execution and request human approval
    # The graph remains suspended until a decision is provided
    decision = interrupt(
        f'About to run Claude Code with request:\n\n{user_prompt}\n\nApprove ? (yes/no, or type a revised request)'
    )

    # Convert the user's decision into a normalized lowercase string
    text = str(decision).strip().lower()

    # If the user approves, update the next_node field
    # The graph will then route execution to the coding agent
    if text in ['y', 'yes', 'approve', 'ok']:
        return {'next_node': 'coding_agent'}

    # If the user denies the request, update the state to stop the workflow
    if text in ['n', 'no', 'deny', 'cancel']:
        return {
            'messages': [
                {'role': 'assistant', 'content': 'Coding request was denied by the user.'}
            ],
            'next_node': 'denied'
        }

    # If the user provides a revised request instead of a yes/no answer,
    # add it as a new user message and route execution back to this node
    return {
        'messages': [{'role': 'user', 'content': text}],
        'next_node': 'accept_coding'
    }


# ====================================
#          Chat Agent Node
# ====================================

# Handle general conversations and casual user messages
def prompt_llm_chat(state: State):

    # Define the system instructions for the chatbot
    # The existing conversation history is included to maintain context
    messages = [
        {'role': 'system', 'content': 'You are a talkative chatbot for fun. Be nice'}
    ] + state['messages']

    # Generate a response using the LLM
    response = llm.invoke(messages)

    # Return the assistant's response to update the conversation history
    return {'messages': [{'role': 'assistant', 'content': response.content}]}


# ====================================
#          RAG Agent Node
# ====================================

# Handle knowledge-related questions using Retrieval-Augmented Generation
def prompt_llm_rag(state: State):

    # Extract the latest user message to use it as the search query
    query = state['messages'][-1].content

    # Search the vector database for the three most relevant documents
    # based on semantic similarity with the user's question
    documents = vector_store.similarity_search(query, k=3)

    # Combine the retrieved documents into a single context string
    # Each document is displayed on a separate line
    context = '\n'.join(f'- {doc.page_content}' for doc in documents)

    # Build the prompt containing the retrieved context and conversation history
    messages = [
        {
            'role': 'system',
            'content': f'You are a RAG Agent. Answer the user using only the context below. \
                If the answer is not in it, say you don\'t know.\n\nContext:\n{context}'
        }
    ] + state['messages']

    # Generate an answer using the LLM and the retrieved knowledge
    response = llm.invoke(messages)

    # Return the generated answer to update the conversation history
    return {'messages': [{'role': 'assistant', 'content': response.content}]}


# ====================================
#          Coding Agent Node
# ====================================

# Handle requests involving modifications to the project files
def prompt_llm_code(state: State):

    # Extract the latest user message to use as the instruction for the coding agent
    user_prompt = state['messages'][-1].content

    # Build the absolute path to the workspace directory
    # The workspace is located in the same directory as the current Python script
    workspace = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        'workspace'
    )

    # Execute Claude Code as an external process
    # Pass the user's request as a prompt and set the workspace as the working directory
    result = subprocess.run(
        ['claude', '-p', user_prompt, '--permission-mode', 'acceptEdits'],
        cwd=workspace,
        capture_output=True,
        text=True,
        encoding='utf-8'
    )

    # Extract the command output
    # Use stderr as a fallback if stdout is empty
    output = result.stdout.strip() or result.stderr.strip()

    # Return the coding agent's output to update the conversation history
    return {'messages': [{'role': 'assistant', 'content': output}]}


# ====================================
#        Creation of the graph
# ====================================

# Create a StateGraph using the custom State definition
graph_builder = StateGraph(State)

# Register the different functions as nodes in the graph
graph_builder.add_node('classifier', Classify_intent)
graph_builder.add_node('chat_agent', prompt_llm_chat)
graph_builder.add_node('rag_agent', prompt_llm_rag)
graph_builder.add_node('coding_agent', prompt_llm_code)
graph_builder.add_node('accept_coding', accept_coding)

# Define the starting point of the graph
# Every execution begins with the intent classifier
graph_builder.add_edge(START, 'classifier')

# Define conditional routing after the human approval node
# The next_node field determines where the graph should continue:
# - 'denied' -> END
# - 'coding_agent' -> Execute the coding agent
# - 'accept_coding' -> Ask the user for approval again
graph_builder.add_conditional_edges(
    'accept_coding',
    lambda state: 'end' if state.get('next_node') == 'denied' else state['next_node'],
    {
        'end': END,
        'coding_agent': 'coding_agent',
        'accept_coding': 'accept_coding'
    }
)

# Define conditional routing based on the intent returned by the classifier
# Each category is connected to its corresponding agent
# Coding requests are first sent to the human approval node
graph_builder.add_conditional_edges(
    'classifier',
    lambda state: state['message_intent'],
    {
        'chat': 'chat_agent',
        'knowledge': 'rag_agent',
        'code': 'accept_coding'
    }
)

# Define the ending point for each agent
graph_builder.add_edge('chat_agent', END)
graph_builder.add_edge('rag_agent', END)
graph_builder.add_edge('coding_agent', END)


# ====================================
#        Graph Compilation
# ====================================

# Create an in-memory checkpointer to preserve conversation history
checkpointer = InMemorySaver()

# Compile the graph with the checkpointer enabled
# A checkpointer is required to resume execution after an interrupt
graph = graph_builder.compile(checkpointer=checkpointer)


# ====================================
#        Graph Visualization
# ====================================

# Generate a visual representation of the compiled LangGraph workflow
# The graph structure is exported as a PNG image
graph.get_graph().draw_mermaid_png(output_file_path='graph02.png')


# ====================================
#        Conversation Configuration
# ====================================

# Generate a unique thread ID to identify the current conversation
# This allows LangGraph to retrieve the correct conversation history
config = {'configurable': {'thread_id': uuid.uuid4()}}


# ====================================
#        Main Conversation Loop
# ====================================

# Continuously ask the user for messages and execute the graph
while True:

    # Ask the user to enter a new message
    user_message = input("Enter message: ")

    # Execute the graph with the new user message
    # The classifier determines which agent should handle the request
    result = graph.invoke(
        {'messages': [{'role': 'user', 'content': user_message}]},
        config=config
    )

    # Check whether the graph has been interrupted and requires human input
    while '__interrupt__' in result:

        # Retrieve the approval message generated by the interrupt node
        prompt = result['__interrupt__'][0].value

        # Display the approval request and collect the user's decision
        decision = input(f'{prompt}\n> ')

        # Resume the suspended graph with the user's decision
        # Command(resume=...) provides the value returned by the interrupt() call
        result = graph.invoke(
            Command(resume=decision),
            config=config
        )

    # Display the content of the last message generated by the graph
    print(result['messages'][-1].content)
