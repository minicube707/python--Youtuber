# ====================================
#             Imports
# ====================================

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

# Load environment variables from the .env file
load_dotenv()

# Initialize the language model using Ollama and the Gemma4 E4B model
llm = init_chat_model("ollama:gemma4:e4b")


# ====================================
#          Knowledge Base
# ====================================

# Define a collection of documents containing information
# that will be used by the RAG agent to answer knowledge-related questions
KNOWLEDGE = [
    "NeuralNine is a Youtube channel focused on programming, AI and software engineering tutorials.",
    "LangGraph is a library for building stateful, multi-agent applications on top of LangChain",
    "A StateGraph in LangGraph defines nodes and edges that operate on a shared typed state.",
    "Checkpointers like InMemorySaver left LangGraph persist conversation state across invocations using a thread_id.",
    "RAG (Retrieval-Augmented Generation) combines a retriever over a knowledge base with an LLM to ground answers in source documents."
]

# Initialize an in-memory vector store using the Ollama embedding model
# The embedding model converts text into numerical vectors
vector_store = InMemoryVectorStore(
    OllamaEmbeddings(model="mxbai-embed-large:latest")
)

# Convert each text into a Document object and store all documents
# in the vector database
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
#            Graph State
# ====================================

# Define the custom state shared between all nodes in the graph
class State(TypedDict):

    # Store the conversation messages
    # add_messages ensures that new messages are appended to the existing history
    messages: Annotated[list, add_messages]

    # Store the intent predicted by the classifier
    # The value is None until the classification process is completed
    message_intent: str | None

    # Store the name of the next node to execute
    # This field is used for dynamic routing after human approval
    next_node: str | None


# ====================================
#        Intent Classifier Node
# ====================================

# Analyze the latest user message and determine which agent should handle it
def Classify_intent(state: State):

    # Configure the LLM to return structured output
    # matching the IntentClassifier Pydantic model
    structured_llm = llm.with_structured_output(IntentClassifier)

    # Send the classification instructions and the latest user message to the LLM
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
            # Provide the latest user message as the input to classify
            'role': 'user',
            'content': state['messages'][-1].content
        }
    ])

    # Display the detected intent in the terminal for debugging purposes
    print("DETECTED INTENT:", result.message_intent)

    # Update the graph state with the detected intent
    return {'message_intent': result.message_intent}


# ====================================
#         Human Approval Node
# ====================================

# Ask the user for permission before executing a coding request
def accept_coding(state: State):

    # Retrieve the latest coding instruction from the conversation history
    user_prompt = state['messages'][-1].content

    # Pause graph execution and request human approval
    # LangGraph saves the current state and waits for a resume command
    decision = interrupt(
        f'About to run Claude Code with request:\n\n{user_prompt}\n\nApprove ? (yes/no, or type a revised request)'
    )

    # Convert the user's decision into a normalized lowercase string
    text = str(decision).strip().lower()

    # If the user approves the request, route execution to the coding agent
    if text in ['y', 'yes', 'approve', 'ok']:
        return {'next_node': 'coding_agent'}

    # If the user denies the request, add a denial message to the state
    # The next_node field indicates that the graph must stop
    if text in ['n', 'no', 'deny', 'cancel']:
        return {
            'messages': [
                {'role': 'assistant', 'content': 'Coding request was denied by the user.'}
            ],
            'next_node': 'denied'
        }

    # If the user provides a revised request instead of a yes/no answer,
    # add it as a new user message and send it back for preparation
    return {
        'messages': [{'role': 'user', 'content': text}],
        'next_node': 'accept_coding'
    }


# ====================================
#           Chat Agent Node
# ====================================

# Handle general conversations and casual user messages
def prompt_llm_chat(state: State):

    # Define the system instructions for the chatbot
    # Include the existing conversation history to maintain context
    messages = [
        {'role': 'system', 'content': 'You are a talkative chatbot for fun. Be nice'}
    ] + state['messages']

    # Send the messages to the LLM and generate a response
    response = llm.invoke(messages)

    # Return the assistant's response to update the conversation history
    return {
        'messages': [
            {'role': 'assistant', 'content': response.content}
        ]
    }


# ====================================
#            RAG Agent Node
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
    # The system message instructs the LLM to answer only using the provided context
    messages = [
        {
            'role': 'system',
            'content': f'You are a RAG Agent. Answer the user using only the context below. \
                If the answer is not in it, say you don\'t know.\n\nContext:\n{context}'
        }
    ] + state['messages']

    # Send the context and conversation history to the LLM
    response = llm.invoke(messages)

    # Return the generated answer to update the conversation history
    return {
        'messages': [
            {'role': 'assistant', 'content': response.content}
        ]
    }


# ====================================
#          Coding Agent Node
# ====================================

# Handle requests involving modifications to the project files
def prompt_llm_code(state: State):

    # Extract the latest prepared coding instruction
    # This instruction was generated by the prepare_coding_request node
    user_prompt = state['messages'][-1].content

    # Build the absolute path to the workspace directory
    # The workspace is located in the same directory as the current Python script
    workspace = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        'workspace'
    )

    # Execute Claude Code as an external process
    # Pass the prepared instruction as a prompt
    # Set the workspace as the working directory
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
    return {
        'messages': [
            {'role': 'assistant', 'content': output}
        ]
    }


# ====================================
#       Coding Request Preparation
# ====================================

# Rewrite the user's coding request into a clearer and more structured instruction
# This node helps Claude Code understand exactly what needs to be done
def prepare_coding_request(state: State):

    # Build a prompt asking the LLM to reformulate the latest coding request
    # The full conversation history is included to preserve the original context
    messages = [
        {
            'role': 'system',
            'content': 'Rewrite the latest user coding rquest into a clear instruction for Claude Code. Use the conversation history as context. Only output the instruction, no explanation.'
        }
    ] + state['messages']

    # Ask the LLM to generate a clearer and more actionable coding instruction
    response = llm.invoke(messages)

    # Add the reformulated instruction as a new user message
    # The following nodes will use this prepared instruction
    return {
        'messages': [
            {'role': 'user', 'content': response.content}
        ]
    }


# ====================================
#        Creation of the graph
# ====================================

# Create a StateGraph using the custom State definition
graph_builder = StateGraph(State)

# Register all the functions as nodes in the graph
# Each node is responsible for a specific task
graph_builder.add_node('classifier', Classify_intent)
graph_builder.add_node('chat_agent', prompt_llm_chat)
graph_builder.add_node('rag_agent', prompt_llm_rag)
graph_builder.add_node('coding_agent', prompt_llm_code)
graph_builder.add_node('accept_coding', accept_coding)
graph_builder.add_node('prepare_coding_request', prepare_coding_request)


# ====================================
#          Graph Connections
# ====================================

# Define the starting point of the graph
# Every execution begins with the intent classifier
graph_builder.add_edge(START, 'classifier')

# Connect the request preparation node to the human approval node
# Every coding request must be reformulated before being presented to the user
graph_builder.add_edge('prepare_coding_request', 'accept_coding')

# Define conditional routing after the human approval node
# The next_node field determines where the graph should continue:
#
# - 'denied' -> Stop the graph execution
# - 'coding_agent' -> Execute the coding agent
# - 'accept_coding' -> Prepare the revised request again
#
# This allows the user to approve, deny or modify a coding request
graph_builder.add_conditional_edges(
    'accept_coding',
    lambda state: 'end' if state.get('next_node') == 'denied' else state['next_node'],
    {
        'end': END,
        'coding_agent': 'coding_agent',
        'accept_coding': 'prepare_coding_request'
    }
)

# Define conditional routing based on the intent returned by the classifier
# Each category is connected to its corresponding agent:
#
# - chat -> Chat agent
# - knowledge -> RAG agent
# - code -> Coding request preparation
graph_builder.add_conditional_edges(
    'classifier',
    lambda state: state['message_intent'],
    {
        'chat': 'chat_agent',
        'knowledge': 'rag_agent',
        'code': 'prepare_coding_request'
    }
)


# ====================================
#          Graph Endpoints
# ====================================

# Define the ending point for each agent
# Once an agent has completed its task, the graph execution stops
graph_builder.add_edge('chat_agent', END)
graph_builder.add_edge('rag_agent', END)
graph_builder.add_edge('coding_agent', END)


# ====================================
#          Graph Compilation
# ====================================

# Create an in-memory checkpointer to preserve conversation history
checkpointer = InMemorySaver()

# Compile the graph with the checkpointer enabled
# The checkpointer is required to save and resume graph execution after an interrupt
graph = graph_builder.compile(checkpointer=checkpointer)


# ====================================
#         Graph Visualization
# ====================================

# Generate a visual representation of the compiled LangGraph workflow
# Export the graph structure as a PNG image using Mermaid
graph.get_graph().draw_mermaid_png(output_file_path='graph03.png')


# ====================================
#       Conversation Configuration
# ====================================

# Generate a unique thread ID to identify the current conversation
# This allows LangGraph to retrieve the correct conversation history
config = {
    'configurable': {
        'thread_id': uuid.uuid4()
    }
}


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

