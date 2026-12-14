from dotenv import load_dotenv
from typing import Annotated, Literal

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model

from typing_extensions import TypedDict


# Load environment variables from the .env file.
# This allows the application to access configuration values stored in the environment.
load_dotenv()


# Initialize the language model using Ollama.
# In this case, we use the Qwen3 model with 1.7 billion parameters.
llm = init_chat_model(
    "ollama:qwen3:1.7b"
)


# Define the structure of the graph state.
# The state contains a list of messages exchanged between the user and the chatbot.
# The add_messages function allows new messages to be appended to the existing message history.
class State(TypedDict):
    messages: Annotated[list, add_messages]


# Create a StateGraph using the previously defined State structure.
# This graph will manage the flow of information between the different nodes.
graph_builder = StateGraph(State)


# Define the chatbot node.
# This function receives the current state, sends the conversation history to the LLM,
# and returns the model's response as a new message.
def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}


# Add the chatbot node to the graph and define its execution flow.
# The graph starts at START, executes the chatbot node, and then reaches END.
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)


# Compile the graph to make it executable.
# Generate a Mermaid diagram representing the graph structure and save it as an image.
graph = graph_builder.compile()

graph.get_graph().draw_mermaid_png(output_file_path='simple.png')


# Ask the user to enter a message and pass it to the graph.
# The initial state contains the user's message, which is processed by the chatbot node.
user_input = input("Enter a message: ")
state = graph.invoke({"messages": [{"role": "user", "content": user_input}]})


# Display the content of the chatbot's last response.
print(state["messages"][-1].content)