# 🚀 LangGraph Learning Journey

## 📚 Overview

Welcome to a comprehensive LangGraph learning repository! This project provides hands-on examples and exercises to master LangGraph - a powerful framework for building stateful, multi-actor applications with Large Language Models (LLMs).

## 🎯 Learning Objectives

By working through this repository, you will learn:
- **Core LangGraph concepts**: Nodes, Edges, State, and Graphs
- **State management**: How to design and manage shared state across nodes
- **Tool integration**: Connecting AI agents with external tools and APIs
- **Graph patterns**: Sequential, conditional, and parallel execution flows
- **ReAct agents**: Implementing reasoning and acting patterns
- **Memory systems**: Building chatbots with conversation memory
- **Visualization**: Creating and understanding graph structures with Mermaid

## 📁 Repository Structure

```
langgraph_learning/
├── 📄 README.md                    # This comprehensive guide
├── 📄 LEARNING_PATH.md            # Structured learning progression
├── 📄 CONCEPTS.md                 # Core LangGraph concepts explained
│
├── 📚 exercise/                    # Beginner exercises
│   ├── excercise_personalised_greeting.py  # Basic state manipulation
│   ├── exc_sequential_node.py             # Sequential node execution
│   ├── excercise_mp.py                    # Multiple input processing
│   └── ex_router.py                       # Basic routing logic
│
└── 🏗️ Graph/                       # Advanced implementations
    ├── simple_graph.py             # Basic graph structure
    ├── sequential_node.py          # Sequential processing
    ├── router.py                   # Conditional routing
    ├── multiple_inputs.py          # Multi-input handling
    ├── simple_chatbot.py           # Basic chatbot
    ├── chat_bot_memory.py          # Chatbot with memory
    ├── check_agent.py              # Tool-calling agent
    └── react_agent.py              # Full ReAct implementation
```

## 🛠️ Prerequisites and Setup

### Required Packages
```bash
pip install langgraph
pip install langchain
pip install langchain-openai
pip install langchain-core
pip install python-dotenv
```

### Environment Setup
1. **Create a `.env` file** in your project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here  # if using Anthropic
```

2. **Activate virtual environment** (recommended):
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate      # Linux/Mac
```

## 📖 Core Concepts

### 1. What is LangGraph?

LangGraph is a framework for building **stateful, multi-actor applications** with LLMs. Key features:
- **State Management**: Shared state across multiple processing steps
- **Graph Structure**: Nodes (functions) connected by edges (data flow)
- **Conditional Logic**: Dynamic routing based on state or conditions
- **Tool Integration**: Connect LLMs with external tools and APIs

### 2. LangGraph Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   START     │───►│    Node 1   │───►│    Node 2   │
│   (State)   │    │  (Process)  │    │  (Process)  │
└─────────────┘    └─────────────┘    └─────────────┘
                           │                  │
                           ▼                  ▼
                   ┌─────────────┐    ┌─────────────┐
                   │   State     │───►│     END     │
                   │  Updated    │    │  (Result)   │
                   └─────────────┘    └─────────────┘
```

### 3. Key Components

#### State (TypedDict)
```python
from typing import TypedDict

class AgentState(TypedDict):
    messages: list  # Conversation history
    user_input: str # Current user input
    result: str     # Processing result
```

#### Nodes (Functions)
```python
def processing_node(state: AgentState) -> AgentState:
    """Process the state and return updated state"""
    # Your processing logic here
    state['result'] = f"Processed: {state['user_input']}"
    return state
```

#### Graph (StateGraph)
```python
from langgraph.graph import StateGraph

graph = StateGraph(AgentState)
graph.add_node("process", processing_node)
graph.set_entry_point("process")
graph.set_finish_point("process")
app = graph.compile()
```

## 🎓 Learning Path

### 🌱 **Beginner Level** (exercise/ folder)

#### 1. **Personal Greeting** (`excercise_personalised_greeting.py`)
**Concept**: Basic state manipulation
```python
# Learn: State schema, node functions, graph compilation
result = app.invoke({"name": "Alice", "greeting": "Welcome!"})
```

#### 2. **Sequential Nodes** (`exc_sequential_node.py`)
**Concept**: Chain multiple processing steps
```python
# Learn: Node chaining, state flow, edge connections
graph.add_edge('first_node', 'second_node')
```

#### 3. **Multiple Inputs** (`excercise_mp.py`)
**Concept**: Complex state with multiple data types
```python
# Learn: List processing, conditional operations
state = {"name": "Bob", "data": [1,2,3], "operation": "add"}
```

#### 4. **Basic Router** (`ex_router.py`)
**Concept**: Conditional routing
```python
# Learn: Conditional edges, decision functions
graph.add_conditional_edges("router", decision_function, {...})
```

### 🚀 **Intermediate Level** (Graph/ folder)

#### 5. **Simple Graph** (`simple_graph.py`)
**Concept**: Graph fundamentals with visualization

#### 6. **Advanced Sequential** (`sequential_node.py`)
**Concept**: Complex sequential processing

#### 7. **Advanced Router** (`router.py`)
**Concept**: Multi-path conditional routing

#### 8. **Multiple Inputs Advanced** (`multiple_inputs.py`)
**Concept**: Complex data processing patterns

### 🔥 **Advanced Level** (Graph/ folder)

#### 9. **Simple Chatbot** (`simple_chatbot.py`)
**Concept**: LLM integration basics
```python
# Learn: LLM integration, message handling
llm = ChatOpenAI(model="gpt-4o-mini")
response = llm.invoke(state['messages'])
```

#### 10. **Memory Chatbot** (`chat_bot_memory.py`)
**Concept**: Persistent conversation memory
```python
# Learn: Message history, state persistence
messages: list[Union[HumanMessage, AIMessage]]
```

#### 11. **Tool Agent** (`check_agent.py`)
**Concept**: Tool calling and integration
```python
# Learn: Tool binding, function calling
@tool
def calculator(a: int, b: int) -> int:
    return a + b
```

#### 12. **ReAct Agent** (`react_agent.py`)
**Concept**: Full reasoning and acting agent
```python
# Learn: ReAct pattern, tool loops, conditional execution
def should_continue(state):
    return "continue" if has_tool_calls else "end"
```

## 🛠️ Implementation Patterns

### Pattern 1: Basic Node Processing
```python
def processing_node(state: AgentState) -> AgentState:
    """Standard node processing pattern"""
    # 1. Extract data from state
    input_data = state['input']
    
    # 2. Process the data
    result = process_data(input_data)
    
    # 3. Update state
    state['output'] = result
    
    # 4. Return updated state
    return state
```

### Pattern 2: Conditional Routing
```python
def router_function(state: AgentState) -> str:
    """Conditional routing based on state"""
    if state['condition'] == 'A':
        return "path_a"
    elif state['condition'] == 'B':
        return "path_b"
    else:
        return "default_path"

# Add conditional edges
graph.add_conditional_edges(
    "router_node",
    router_function,
    {
        "path_a": "node_a",
        "path_b": "node_b", 
        "default_path": "default_node"
    }
)
```

### Pattern 3: Tool Integration
```python
from langchain_core.tools import tool

@tool
def search_tool(query: str) -> str:
    """Search tool implementation"""
    return f"Results for: {query}"

# Bind tools to model
model = ChatOpenAI().bind_tools([search_tool])
```

### Pattern 4: Message Management
```python
from langchain_core.messages import HumanMessage, AIMessage

def chat_node(state: AgentState) -> AgentState:
    """Chat processing with message history"""
    # Add user message
    user_msg = HumanMessage(content=state['user_input'])
    state['messages'].append(user_msg)
    
    # Get AI response
    ai_response = model.invoke(state['messages'])
    state['messages'].append(ai_response)
    
    return state
```

## 🎨 Visualization with Mermaid

All examples include Mermaid diagram generation:

```python
# Generate visualization
mermaid_code = app.get_graph().draw_mermaid()
print(mermaid_code)

# Save to file
with open("graph.mmd", "w") as f:
    f.write(mermaid_code)
```

**View your graphs**: Copy the mermaid code to [mermaid.live](https://mermaid.live/)

## 🔧 Running the Examples

### Basic Examples (exercise/)
```bash
cd exercise
python excercise_personalised_greeting.py
python exc_sequential_node.py
python excercise_mp.py
python ex_router.py
```

### Advanced Examples (Graph/)
```bash
cd Graph
python simple_graph.py
python sequential_node.py
python router.py
python simple_chatbot.py
python chat_bot_memory.py
python check_agent.py
python react_agent.py
```

## 🐛 Troubleshooting

### Common Issues

#### 1. Import Errors
```bash
# Install missing packages
pip install langgraph langchain langchain-openai
```

#### 2. API Key Issues
```python
# Check environment variables
import os
print(os.getenv('OPENAI_API_KEY'))  # Should not be None
```

#### 3. State Type Errors
```python
# Ensure state matches TypedDict schema
class AgentState(TypedDict):
    required_field: str  # Make sure this exists in your state
```

#### 4. Graph Compilation Errors
```python
# Check all nodes are connected
graph.add_node("node_name", node_function)
graph.set_entry_point("node_name")
graph.set_finish_point("node_name")
```

## 📊 Progress Tracking

### Beginner Checklist ✅
- [ ] Understand StateGraph basics
- [ ] Create simple nodes
- [ ] Connect nodes with edges
- [ ] Run first graph
- [ ] Generate Mermaid visualization

### Intermediate Checklist ✅
- [ ] Implement conditional routing
- [ ] Process multiple data types
- [ ] Chain complex operations
- [ ] Handle errors gracefully
- [ ] Optimize state management

### Advanced Checklist ✅
- [ ] Integrate with LLMs
- [ ] Implement tool calling
- [ ] Build conversation memory
- [ ] Create ReAct agents
- [ ] Deploy production systems

## 🌟 Best Practices

### State Design
- Keep state minimal but complete
- Use clear, descriptive field names
- Type your state with TypedDict
- Avoid deeply nested structures

### Node Implementation
- Single responsibility principle
- Clear input/output contracts
- Proper error handling
- Immutable when possible

### Graph Structure
- Logical flow design
- Clear entry and exit points
- Meaningful node names
- Appropriate conditional logic

## 📚 Additional Resources

- [LangGraph Documentation](https://python.langchain.com/docs/langgraph)
- [LangChain Documentation](https://python.langchain.com/docs/)
- [Mermaid Diagram Syntax](https://mermaid.js.org/)
- [OpenAI API Documentation](https://platform.openai.com/docs)

## 🤝 Contributing

This is a learning repository. Feel free to:
- Add new examples
- Improve documentation
- Fix bugs or issues
- Share your implementations
- Create additional exercises

## 📄 License

This project is for educational purposes. Please respect API terms of service and rate limits.

---

## 🎉 Happy Learning!

Start with the exercise folder and progress through the examples. Each file builds upon previous concepts, creating a comprehensive learning journey through LangGraph capabilities.

**Remember**: The best way to learn is by doing. Run the examples, modify them, break them, and fix them. That's how you truly understand LangGraph! 🚀