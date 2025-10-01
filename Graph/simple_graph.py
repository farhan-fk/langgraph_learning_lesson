
from typing import Dict, TypedDict
from langgraph.graph import StateGraph # framework that helps you design and manage the flow of tasks in your application using a graph structure

# We now create an AgentState - shared data structure that keeps track of information as your application runs. 

class AgentState(TypedDict): # Our state schema
    message : str # A message to be processed

def anything_node(state: AgentState)->AgentState: # A node function that processes the state
    """A simple node that processes the message in the state."""
    state['message'] = f"Hello, I get updated at each node and this is what you said on entering this node: {state['message']}"
    return state

graph = StateGraph(AgentState) # Define a StateGraph that uses AgentState as its state type
graph.add_node("say_anything", anything_node) # Add a node to the graph

graph.set_entry_point("say_anything") # Set the entry point of the graph
graph.set_finish_point("say_anything") # Set the finish point of the graph

app = graph.compile() # Compile the graph into an executable application

result = app.invoke({"message":"updating to new state at this node"})
print(result["message"])# Access the updated message from the result state


# # Generate and display Mermaid code
# print("🎨 Generated Mermaid Code:")
# print("=" * 60)

# # Get the Mermaid code from your graph
# mermaid_code = app.get_graph().draw_mermaid()
# print(mermaid_code)

# print("=" * 60)
# print("💡 Copy the above code to https://mermaid.live/ to visualize your graph!")
# print("📋 Your graph structure: START → say_anything → END")

# # Save Mermaid code to file
# with open("graph.mmd", "w") as f:
#     f.write(mermaid_code)
# print("✅ Mermaid code saved to 'graph.mmd' file")

