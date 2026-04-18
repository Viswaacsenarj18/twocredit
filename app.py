"""Main application entry point for RAG Agent Assistant."""

import sys
from rag.agent import RAGAgent
from memory.memory import ConversationMemory
from config import DATA_DIR

def main():
    """Initialize and run the RAG Agent."""
    print("Initializing RAG Agent Assistant...")
    
    # Initialize memory
    memory = ConversationMemory()
    
    # Initialize RAG agent
    agent = RAGAgent(memory=memory)
    
    # Load data
    print(f"Loading data from {DATA_DIR}...")
    agent.load_documents(DATA_DIR)
    
    # Start interactive loop
    print("\nRAG Agent Assistant Ready!")
    print("Type 'exit' to quit.\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            response = agent.query(user_input)
            print(f"Agent: {response}\n")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()
