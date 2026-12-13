from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langgraph.graph import MessagesState, StateGraph, START, END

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

# Create a StateGraph using MessagesState to manage the conversation history
graph_builder = StateGraph(MessagesState)

# Register the LLM function as a node in the graph
graph_builder.add_node(prompt_llm)

# Define the execution flow: START -> prompt_llm -> END
graph_builder.add_edge(START, 'prompt_llm')
graph_builder.add_edge('prompt_llm', END)

# Compile the graph to create an executable LangGraph application
graph = graph_builder.compile()


# Ask the user to enter a message
user_message = input("Enter messge: ")

# Execute the graph with the user's message as the initial conversation state
# and print the final result returned by the graph
print(graph.invoke({'messages': [{'role': 'user', 'content': user_message}]}))
