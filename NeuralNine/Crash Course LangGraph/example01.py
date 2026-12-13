import uuid
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langgraph.graph import MessagesState, StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

# Load environment variables into the application
load_dotenv()

# Initialize the language model using Ollama and the Qwen3 1.7B model
llm = init_chat_model("ollama:qwen3:1.7b")


# Define a node that sends the conversation messages to the LLM
# and returns the model's response as a new message in the state
def prompt_llm(state: MessagesState):
    response = llm.invoke(state['messages'])
    return {'messages': [response]}


# ====================================
#        Creation of the graph
# ====================================

# Create a StateGraph using MessagesState to manage conversation messages
graph_builder = StateGraph(MessagesState)

# Register the LLM function as a node in the graph
graph_builder.add_node(prompt_llm)

# Define the execution flow: START -> prompt_llm -> END
graph_builder.add_edge(START, 'prompt_llm')
graph_builder.add_edge('prompt_llm', END)

# Create an in-memory checkpointer to save the graph state between executions
checkpointer = InMemorySaver()

# Compile the graph with the checkpointer to enable conversation memory
graph = graph_builder.compile(checkpointer=checkpointer)

# Generate a unique thread ID to identify the current conversation
# This ID allows LangGraph to retrieve the correct conversation history
config = {'configurable': {'thread_id': uuid.uuid4()}}


# Run the graph continuously to allow multiple user interactions
while True:

    # Ask the user to enter a new message
    user_message = input("Enter messge: ")

    # Execute the graph with the user's message
    # The same thread_id allows LangGraph to maintain the conversation history
    # across multiple executions
    print(graph.invoke(
        {'messages': [{'role': 'user', 'content': user_message}]},
        config=config
    ))
