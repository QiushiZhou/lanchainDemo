"""
Test script to verify AI thinking process capture
"""
import sys
import io

# Fix Windows encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from sql_agent import get_agent

def test_thinking_steps():
    """Test the ask_db_with_steps method"""
    print("=== Testing AI Thinking Process Capture ===\n")
    
    agent = get_agent()
    
    # Simple test question
    question = "Show me the top 5 employees"
    
    print(f"Question: {question}\n")
    print("="*60)
    
    # Call with steps
    result = agent.ask_db_with_steps(question)
    
    print(f"\n✅ Success: {result.get('success', False)}")
    print(f"📊 Total Steps: {result.get('total_steps', 0)}")
    print(f"\n💬 Final Answer:\n{result.get('answer', 'No answer')}")
    
    # Display steps
    steps = result.get('steps', [])
    if steps:
        print(f"\n🧠 Thinking Process ({len(steps)} steps):\n")
        for step in steps:
            print(f"Step {step['step_number']}: {step['action']}")
            if step.get('action_input'):
                print(f"  Input: {step['action_input'][:100]}...")
            if step.get('observation'):
                print(f"  Result: {step['observation'][:100]}...")
            print()
    else:
        print("\n⚠️ WARNING: No intermediate steps captured!")
        print("This means the thinking process feature is not working.")
    
    print("="*60)

if __name__ == "__main__":
    test_thinking_steps()



