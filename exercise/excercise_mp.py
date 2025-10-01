from typing import Dict, TypedDict
from langgraph.graph import StateGraph # framework that helps you design and manage the flow of tasks


# We will create an AgentState - shared data structure that keeps track of information as your application runs.
class AgentState(TypedDict): # Our state schema
    name: str # User's name
    data: list[int] # List of integer values
    operation: str # Operation to perform: "add" or "multiply"
    result: str # Result message

def process_data_node(state: AgentState) -> AgentState: # A node function that processes the state
    """A node that processes the data and will do conditional operations."""
    if state['operation'] == "add":
        state['result'] = f"Hey {state['name']}, the sum of your data is {sum(state['data'])}."
    elif state['operation'] == "multiply":
        product = 1
        for num in state['data']:
            product *= num
        state['result'] = f"Hey {state['name']}, the product of your data is {product}."
    return state

graph= StateGraph(AgentState) # Define a StateGraph that uses AgentState as its state type
graph.add_node('process_data_node', process_data_node) # Add a node to the graph    
graph.set_entry_point('process_data_node') # Set the entry point of the graph
graph.set_finish_point('process_data_node') # Set the finish point of the graph
app = graph.compile() # Compile the graph into an executable application

input= {"name":"Farhan",                                                            
        "data":[2,3,4,5],
        "operation":"add"} # Change "add" to "multiply" to test multiplication
result = app.invoke(input)
print(result['result']) # Access the updated name from the result state