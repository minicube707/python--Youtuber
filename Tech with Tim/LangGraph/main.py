from dotenv import load_dotenv
from typing import Annotated, Literal

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model

from pydantic import BaseModel, Field

from typing_extensions import TypedDict


# Load environment variables from the .env file.
# This allows the application to access configuration settings stored in the environment.
load_dotenv()


# Initialize the language model using Ollama.
# The chatbot uses the Qwen3 model with 1.7 billion parameters.
llm = init_chat_model(
    "ollama:qwen3:1.7b"
)


# Define a Pydantic model to classify user messages.
# The model ensures that the classification output follows a predefined structure.
# A message can only be classified as either "emotional" or "logical".
class MessageClassifier(BaseModel):
    message_type: Literal["emotional", "logical"] = Field(
        ...,
        description="Classify if the message requires an emotional (therapist) or logical response."
    )


# Define the graph state, which stores the conversation history and message classification.
# The add_messages function ensures that new messages are appended to the existing conversation.
# message_type stores the category assigned by the classifier.
class State(TypedDict):
    messages: Annotated[list, add_messages]
    message_type: str | None


# Analyze the user's latest message and determine its category.
# Structured output ensures that the LLM returns a classification matching the MessageClassifier schema.
def classify_message(state: State):
    last_message = state["messages"][-1]
    classifier_llm = llm.with_structured_output(MessageClassifier)

    result = classifier_llm.invoke([
        {
            "role": "system",
            "content": """Classify the user message as either:
            - 'emotional': if it asks for emotional support, therapy, deals with feelings, or personal problems
            - 'logical': if it asks for facts, information, logical analysis, or practical solutions
            """
        },
        {"role": "user", "content": last_message.content}
    ])
    return {"message_type": result.message_type}


# Route the conversation according to the classification result.
# Emotional messages are sent to the therapist agent, while logical messages are sent to the logical agent.
def router(state: State):
    message_type = state.get("message_type", "logical")
    if message_type == "emotional":
        return {"next": "therapist"}

    return {"next": "logical"}


# Define the therapist agent, which handles emotionally oriented messages.
# Its system prompt instructs the LLM to show empathy, validate the user's feelings,
# and encourage emotional reflection rather than immediately proposing practical solutions.
def therapist_agent(state: State):
    last_message = state["messages"][-1]

    messages = [
        {"role": "system",
         "content": """You are a compassionate therapist. Focus on the emotional aspects of the user's message.
                        Show empathy, validate their feelings, and help them process their emotions.
                        Ask thoughtful questions to help them explore their feelings more deeply.
                        Avoid giving logical solutions unless explicitly asked."""
         },
        {
            "role": "user",
            "content": last_message.content
        }
    ]
    reply = llm.invoke(messages)
    return {"messages": [{"role": "assistant", "content": reply.content}]}


# Define the logical agent, which handles factual and practical requests.
# Its system prompt instructs the LLM to provide objective, concise, and evidence-based answers,
# while avoiding emotional support or unnecessary personal interpretations.
def logical_agent(state: State):
    last_message = state["messages"][-1]

    messages = [
        {"role": "system",
         "content": """You are a purely logical assistant. Focus only on facts and information.
            Provide clear, concise answers based on logic and evidence.
            Do not address emotions or provide emotional support.
            Be direct and straightforward in your responses."""
         },
        {
            "role": "user",
            "content": last_message.content
        }
    ]
    reply = llm.invoke(messages)
    return {"messages": [{"role": "assistant", "content": reply.content}]}


# Create the LangGraph workflow and register all the processing nodes.
# Each node is responsible for a specific task: classification, routing, or generating a response.
graph_builder = StateGraph(State)

graph_builder.add_node("classifier", classify_message)
graph_builder.add_node("router", router)
graph_builder.add_node("therapist", therapist_agent)
graph_builder.add_node("logical", logical_agent)


# Define the execution flow of the graph.
# The workflow starts with message classification, then passes the result to the router.
graph_builder.add_edge(START, "classifier")
graph_builder.add_edge("classifier", "router")


# Add conditional edges to dynamically select the appropriate agent.
# The router checks the "next" value in the state and redirects execution
# to either the therapist node or the logical node.
graph_builder.add_conditional_edges(
    "router",
    lambda state: state.get("next"),
    {"therapist": "therapist", "logical": "logical"}
)


# Both agents terminate the workflow after generating their responses.
graph_builder.add_edge("therapist", END)
graph_builder.add_edge("logical", END)


# Compile the graph into an executable workflow.
# Generate a Mermaid diagram to visualize the graph architecture and save it as an image.
graph = graph_builder.compile()

graph.get_graph().draw_mermaid_png(output_file_path='main.png')


# Define the main chatbot loop.
# The conversation state is preserved between user interactions, allowing the chatbot
# to maintain the message history throughout the session.
# The loop continues until the user enters "exit".
def run_chatbot():
    state = {"messages": [], "message_type": None}

    while True:
        user_input = input("Message: ")
        if user_input == "exit":
            print("Bye")
            break

        # Append the new user message to the existing conversation history.
        state["messages"] = state.get("messages", []) + [
            {"role": "user", "content": user_input}
        ]

        # Execute the graph with the updated state.
        # The classifier, router, and selected agent are executed automatically.
        state = graph.invoke(state)

        # Display the latest assistant response if a message is available.
        if state.get("messages") and len(state["messages"]) > 0:
            last_message = state["messages"][-1]
            print(f"Assistant: {last_message.content}")


# Ensure that the chatbot starts only when this script is executed directly,
# rather than when it is imported as a module in another Python file.
if __name__ == "__main__":
    run_chatbot()
