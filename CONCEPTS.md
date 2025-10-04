# 🧠 LangGraph Core Concepts

## 📋 Table of Contents
- [State Management](#state-management)
- [Nodes and Functions](#nodes-and-functions)
- [Edges and Flow Control](#edges-and-flow-control)
- [Graph Compilation](#graph-compilation)
- [Tool Integration](#tool-integration)
- [Message Handling](#message-handling)
- [Conditional Logic](#conditional-logic)
- [Error Handling](#error-handling)

## 🔄 State Management

### What is State?
State in LangGraph is a **shared data structure** that flows through your graph. It's like a container that carries information between different processing steps.

### State Definition
```python
from typing import TypedDict, List

class AgentState(TypedDict):
    # Basic types
    name: str
    age: int
    active: bool
    
    # Collections
    messages: List[str]
    data: List[int]
    
    # Optional fields
    result: str  # Will be computed during processing
```

### State Flow Patterns

#### 1. **Accumulative Pattern**
```python
def accumulate_node(state: AgentState) -> AgentState:
    """Add to existing state without losing previous data"""
    state['messages'].append("New message")
    state['counter'] = state.get('counter', 0) + 1
    return state
```

#### 2. **Transformative Pattern**
```python
def transform_node(state: AgentState) -> AgentState:
    """Transform existing data into new format"""
    state['processed_data'] = [x * 2 for x in state['data']]
    state['summary'] = f"Processed {len(state['data'])} items"
    return state
```

#### 3. **Conditional Pattern**
```python
def conditional_node(state: AgentState) -> AgentState:
    """Update state based on conditions"""
    if state['score'] > 80:
        state['grade'] = 'A'
        state['message'] = 'Excellent work!'
    else:
        state['grade'] = 'B'
        state['message'] = 'Good effort!'
    return state
```

## 🔧 Nodes and Functions

### Node Anatomy
```python
def my_node(state: AgentState) -> AgentState:
    """
    Node function template
    
    Args:
        state: Current state of the graph
        
    Returns:
        Updated state with new/modified data
    """
    # 1. Extract what you need from state
    input_data = state['input']
    
    # 2. Process the data
    result = your_processing_logic(input_data)
    
    # 3. Update state
    state['output'] = result
    
    # 4. Return updated state
    return state
```

### Node Types

#### 1. **Processing Nodes**
```python
def calculation_node(state: AgentState) -> AgentState:
    """Perform calculations on state data"""
    numbers = state['numbers']
    state['sum'] = sum(numbers)
    state['average'] = sum(numbers) / len(numbers)
    state['max'] = max(numbers)
    return state
```

#### 2. **Validation Nodes**
```python
def validation_node(state: AgentState) -> AgentState:
    """Validate and clean state data"""
    # Validate required fields
    if not state.get('email'):
        state['errors'] = state.get('errors', []) + ['Email required']
    
    # Clean data
    if 'phone' in state:
        state['phone'] = state['phone'].replace('-', '').replace(' ', '')
    
    state['is_valid'] = len(state.get('errors', [])) == 0
    return state
```

#### 3. **Integration Nodes**
```python
def api_call_node(state: AgentState) -> AgentState:
    """Make external API calls"""
    try:
        response = make_api_call(state['query'])
        state['api_result'] = response
        state['status'] = 'success'
    except Exception as e:
        state['error'] = str(e)
        state['status'] = 'failed'
    return state
```

## ➡️ Edges and Flow Control

### Edge Types

#### 1. **Simple Edges**
```python
# Direct connection between nodes
graph.add_edge('node_a', 'node_b')
```

#### 2. **Conditional Edges**
```python
def routing_logic(state: AgentState) -> str:
    """Decide which path to take based on state"""
    if state['score'] > 90:
        return 'excellent_path'
    elif state['score'] > 70:
        return 'good_path'
    else:
        return 'needs_improvement_path'

graph.add_conditional_edges(
    'evaluation_node',  # Source node
    routing_logic,      # Decision function
    {
        'excellent_path': 'reward_node',
        'good_path': 'encourage_node',
        'needs_improvement_path': 'help_node'
    }
)
```

#### 3. **Entry and Exit Points**
```python
# Set where the graph starts
graph.set_entry_point('start_node')

# Set where the graph can end
graph.set_finish_point('end_node')
graph.set_finish_point('error_node')  # Multiple exit points allowed
```

### Flow Patterns

#### 1. **Linear Flow**
```
START → Node1 → Node2 → Node3 → END
```

#### 2. **Branching Flow**
```
START → Router → Node1 → END
                ├─ Node2 → END
                └─ Node3 → END
```

#### 3. **Looping Flow**
```
START → Process → Check → Process (loop)
                      └─ END (when done)
```

## ⚙️ Graph Compilation

### Compilation Process
```python
from langgraph.graph import StateGraph

# 1. Create graph
graph = StateGraph(AgentState)

# 2. Add nodes
graph.add_node('process', process_node)
graph.add_node('validate', validate_node)

# 3. Add edges
graph.add_edge('process', 'validate')

# 4. Set entry/exit points
graph.set_entry_point('process')
graph.set_finish_point('validate')

# 5. Compile into executable app
app = graph.compile()

# 6. Run the graph
result = app.invoke(initial_state)
```

### Compilation Options
```python
# Basic compilation
app = graph.compile()

# With debugging
app = graph.compile(debug=True)

# With checkpointing (for persistence)
from langgraph.checkpoint.memory import MemorySaver
app = graph.compile(checkpointer=MemorySaver())
```

## 🛠️ Tool Integration

### Tool Definition
```python
from langchain_core.tools import tool

@tool
def calculator(expression: str) -> str:
    """
    Calculate mathematical expressions safely.
    
    Args:
        expression: Mathematical expression like "2 + 3 * 4"
        
    Returns:
        Result of the calculation
    """
    try:
        # Safe evaluation (in real code, use a proper math parser)
        result = eval(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {str(e)}"

@tool  
def get_weather(city: str) -> str:
    """
    Get weather information for a city.
    
    Args:
        city: Name of the city
        
    Returns:
        Weather description
    """
    # In real implementation, call weather API
    return f"The weather in {city} is sunny and 72°F"
```

### Tool Integration in Nodes
```python
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import ToolNode

# Bind tools to model
tools = [calculator, get_weather]
model = ChatOpenAI(model="gpt-4o-mini").bind_tools(tools)

def agent_node(state: AgentState) -> AgentState:
    """Node that can use tools"""
    response = model.invoke(state['messages'])
    state['messages'].append(response)
    return state

# Create tool execution node
tools_node = ToolNode(tools)

# Add to graph
graph.add_node("agent", agent_node)
graph.add_node("tools", tools_node)
```

### Tool Calling Flow
```python
def should_continue(state: AgentState) -> str:
    """Decide whether to continue with tools or end"""
    last_message = state['messages'][-1]
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "continue"
    else:
        return "end"

graph.add_conditional_edges(
    "agent",
    should_continue,
    {
        "continue": "tools",
        "end": END
    }
)
graph.add_edge("tools", "agent")  # Loop back after tool execution
```

## 💬 Message Handling

### Message Types
```python
from langchain_core.messages import (
    HumanMessage,    # User input
    AIMessage,       # AI response
    SystemMessage,   # System instructions
    ToolMessage      # Tool execution results
)
```

### Message Flow Patterns

#### 1. **Simple Chat**
```python
def chat_node(state: AgentState) -> AgentState:
    """Handle simple chat interaction"""
    # Add user message
    user_msg = HumanMessage(content=state['user_input'])
    state['messages'].append(user_msg)
    
    # Get AI response
    ai_response = model.invoke(state['messages'])
    state['messages'].append(ai_response)
    
    return state
```

#### 2. **System-Prompted Chat**
```python
def system_chat_node(state: AgentState) -> AgentState:
    """Chat with system instructions"""
    system_msg = SystemMessage(content="You are a helpful assistant.")
    messages = [system_msg] + state['messages']
    
    response = model.invoke(messages)
    state['messages'].append(response)
    
    return state
```

#### 3. **Memory-Aware Chat**
```python
def memory_chat_node(state: AgentState) -> AgentState:
    """Chat that remembers conversation history"""
    # Limit memory to last 10 messages to avoid token limits
    recent_messages = state['messages'][-10:]
    
    # Add current user input
    user_msg = HumanMessage(content=state['user_input'])
    recent_messages.append(user_msg)
    
    # Get response
    response = model.invoke(recent_messages)
    
    # Update full message history
    state['messages'].append(user_msg)
    state['messages'].append(response)
    
    return state
```

## 🔀 Conditional Logic

### Decision Functions
```python
def complex_router(state: AgentState) -> str:
    """Complex routing based on multiple conditions"""
    score = state.get('score', 0)
    user_type = state.get('user_type', 'guest')
    has_premium = state.get('has_premium', False)
    
    if user_type == 'admin':
        return 'admin_flow'
    elif has_premium and score > 80:
        return 'premium_high_score'
    elif has_premium:
        return 'premium_flow'
    elif score > 90:
        return 'high_achiever'
    else:
        return 'standard_flow'
```

### Multi-Condition Routing
```python
def multi_condition_router(state: AgentState) -> str:
    """Route based on multiple state fields"""
    conditions = []
    
    if state.get('urgent', False):
        conditions.append('urgent')
    if state.get('vip_user', False):
        conditions.append('vip')
    if state.get('complex_query', False):
        conditions.append('complex')
    
    # Create routing key from conditions
    if 'urgent' in conditions and 'vip' in conditions:
        return 'priority_handling'
    elif 'complex' in conditions:
        return 'specialist_handling'
    elif 'urgent' in conditions:
        return 'fast_track'
    else:
        return 'standard_handling'
```

## 🚨 Error Handling

### Error-Safe Nodes
```python
def safe_processing_node(state: AgentState) -> AgentState:
    """Node with comprehensive error handling"""
    try:
        # Main processing logic
        result = risky_operation(state['input'])
        state['result'] = result
        state['status'] = 'success'
        
    except ValueError as e:
        state['error'] = f"Invalid input: {str(e)}"
        state['status'] = 'input_error'
        
    except ConnectionError as e:
        state['error'] = f"Connection failed: {str(e)}"
        state['status'] = 'connection_error'
        
    except Exception as e:
        state['error'] = f"Unexpected error: {str(e)}"
        state['status'] = 'unknown_error'
        
    return state
```

### Error Recovery Patterns
```python
def error_recovery_router(state: AgentState) -> str:
    """Route based on error status"""
    status = state.get('status', 'unknown')
    
    if status == 'success':
        return 'continue_processing'
    elif status == 'input_error':
        return 'request_better_input'
    elif status == 'connection_error':
        return 'retry_with_backoff'
    else:
        return 'escalate_to_human'
```

### Retry Logic
```python
def retry_node(state: AgentState) -> AgentState:
    """Implement retry logic with backoff"""
    max_retries = 3
    retry_count = state.get('retry_count', 0)
    
    if retry_count >= max_retries:
        state['status'] = 'max_retries_exceeded'
        return state
    
    try:
        result = unreliable_operation(state['input'])
        state['result'] = result
        state['status'] = 'success'
        state['retry_count'] = 0  # Reset on success
        
    except Exception as e:
        state['retry_count'] = retry_count + 1
        state['error'] = str(e)
        state['status'] = 'retry_needed'
        
        # Exponential backoff
        import time
        time.sleep(2 ** retry_count)
    
    return state
```

## 🔄 Advanced Patterns

### State Validation
```python
def validate_state(state: AgentState) -> AgentState:
    """Validate state structure and content"""
    errors = []
    
    # Check required fields
    required_fields = ['user_id', 'session_id']
    for field in required_fields:
        if field not in state:
            errors.append(f"Missing required field: {field}")
    
    # Validate data types
    if 'age' in state and not isinstance(state['age'], int):
        errors.append("Age must be an integer")
    
    # Validate ranges
    if 'score' in state and not (0 <= state['score'] <= 100):
        errors.append("Score must be between 0 and 100")
    
    state['validation_errors'] = errors
    state['is_valid'] = len(errors) == 0
    
    return state
```

### State Transformation
```python
def normalize_state(state: AgentState) -> AgentState:
    """Normalize and clean state data"""
    # Normalize text fields
    if 'name' in state:
        state['name'] = state['name'].strip().title()
    
    # Normalize email
    if 'email' in state:
        state['email'] = state['email'].lower().strip()
    
    # Convert string numbers to integers
    if 'age_str' in state:
        try:
            state['age'] = int(state['age_str'])
            del state['age_str']  # Remove temporary field
        except ValueError:
            state['age'] = None
    
    return state
```

---

These concepts form the foundation of effective LangGraph programming. Master these patterns, and you'll be able to build sophisticated, stateful applications with confidence! 🚀