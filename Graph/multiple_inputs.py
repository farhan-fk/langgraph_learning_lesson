from typing import Dict, TypedDict
from langgraph.graph import StateGraph # framework that helps you design and manage the flow of tasks

# lets define the state schema, which is a shared data structure that keeps track of information as your application runs.
class AgentState(TypedDict): # Our state schema
    name: str # User's name
    values: list[int] # List of integer values
    result:str

def do_something_particular(state:AgentState)->AgentState:
    """This function procees information following way"""
    state['result']= f"Hey {state['name']} your solution of adding list is {sum(state['values'])}"
    return state

graph= StateGraph(AgentState) # Define a StateGraph that uses AgentState as its state type
graph.add_node('do_something_particular', do_something_particular) # Add a node to the graph
graph.set_entry_point('do_something_particular') # Set the entry point of the graph 
graph.set_finish_point('do_something_particular') # Set the finish point of the graph   

app = graph.compile() # Compile the graph into an executable application
result = app.invoke({"name":"Alice", "values":[1,2,3,4,5]})
print(type(result))
print(result['name']) # Access the updated name from the result state
print(result['result']) # Access the personalized greeting from the result state