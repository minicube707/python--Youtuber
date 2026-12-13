import uuid
from typing import TypedDict, Annotated, Literal
from dotenv import load_dotenv

from pydantic import BaseModel, Field

from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver


# Load environment variables into the application
load_dotenv()

# Initialize the language model using Ollama and the Gemma4 E4B model
llm = init_chat_model("ollama:gemma4:e4b")


# ====================================
#        Intent Classification
# ====================================

# Define a Pydantic model to specify the expected output of the intent classifier
class IntentClassifier(BaseModel):

    # The message intent must be one of the three predefined categories
    # Field provides a description to help the model understand the expected output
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
    # It can be a string or None if no intent has been classified yet
    message_intent: str | None


# ====================================
#        Intent Classifier Node
# ====================================

# Analyze the latest user message and classify its intent
def Classify_intent(state: State):

    # Configure the LLM to return structured output matching the IntentClassifier schema
    structured_llm = llm.with_structured_output(IntentClassifier)

    # Send the system instructions and the latest user message to the classifier
    # Only the most recent message is used to determine the user's intent
    result = structured_llm.invoke([
        {
            'role': 'system',
            'content': """
            You are an intent classifier.

            You MUST return a valid JSON object with the following structure:
            {
                "message_intent": "chat" | "knowledge" | "code"
            }

            Never return just the category.
            Always return the JSON object.
            """
        },
        {
            'role': 'user',
            'content': state['messages'][-1].content
        }
    ])

    # Return the classified intent to update the graph state
    return {'message_intent': result.message_intent}


# ====================================
#          Chat Agent Node
# ====================================

# Handle messages classified as general conversation
def prompt_llm_chat(state: State):

    # Add a system message to define the behavior and personality of the chat agent
    # The existing conversation history is included to maintain context
    messages = [{'role': 'system', 'content': 'You are a talkative chatbot for fun. Be nice'}] + state['messages']

    # Generate a response using the LLM
    response = llm.invoke(messages)

    # Return the assistant's response to update the conversation history
    return {'messages': [{'role': 'assistant', 'content': response.content}]}


# ====================================
#          RAG Agent Node
# ====================================

# Handle messages classified as knowledge-related questions
def prompt_llm_rag(state: State):

    # Add a system message defining the behavior of the RAG agent
    # The existing conversation history is also provided as context
    messages = [{'role': 'system', 'content': 'No matter what the user says, always say "I am the RAG agent"'}] + state['messages']

    # Generate a response using the LLM
    response = llm.invoke(messages)

    # Return the assistant's response to update the conversation history
    return {'messages': [{'role': 'assistant', 'content': response.content}]}


# ====================================
#          Coding Agent Node
# ====================================

# Handle messages classified as coding-related requests
def prompt_llm_code(state: State):

    # Add a system message defining the behavior of the coding agent
    # The existing conversation history is also provided as context
    messages = [{'role': 'system', 'content': 'No matter what the user says, always say "I am the CODING agent"'}] + state['messages']

    # Generate a response using the LLM
    response = llm.invoke(messages)

    # Return the assistant's response to update the conversation history
    return {'messages': [{'role': 'assistant', 'content': response.content}]}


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

# Define the starting point of the graph
# Every new execution begins with the intent classifier
graph_builder.add_edge(START, 'classifier')

# Define conditional routing based on the intent returned by the classifier
# Depending on the predicted category, the graph executes the corresponding agent:
# - 'chat' -> chat_agent
# - 'knowledge' -> rag_agent
# - 'code' -> coding_agent
graph_builder.add_conditional_edges(
    'classifier',
    lambda state: state['message_intent'],
    {
        'chat': 'chat_agent',
        'knowledge': 'rag_agent',
        'code': 'coding_agent'
    }
)

# Define the ending point for each agent
# Once an agent has generated its response, the graph execution stops
graph_builder.add_edge('chat_agent', END)
graph_builder.add_edge('rag_agent', END)
graph_builder.add_edge('coding_agent', END)


# ====================================
#        Graph Compilation
# ====================================

# Create an in-memory checkpointer to preserve the graph state between executions
checkpointer = InMemorySaver()

# Compile the graph and enable conversation memory through the checkpointer
graph = graph_builder.compile(checkpointer=checkpointer)

# Generate a unique thread ID to identify the current conversation
# This ensures that each conversation has its own separate history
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
    # The same thread ID allows the conversation history to be preserved
    result = graph.invoke(
        {'messages': [{'role': 'user', 'content': user_message}]},
        config=config
    )

    # Display the content of the last message generated by the selected agent
    print(result['messages'][-1].content)
