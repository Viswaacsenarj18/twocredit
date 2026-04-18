#!/usr/bin/env python
"""Launcher script for RAG Agent Assistant."""

import subprocess
import sys
import os

def clear_screen():
    """Clear terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    """Main launcher menu."""
    while True:
        clear_screen()
        print("\n" + "="*50)
        print("  RAG Agent Assistant Launcher")
        print("="*50 + "\n")
        print("Choose an option:")
        print("1. Run Streamlit Web Interface (Recommended)")
        print("2. Run CLI Interface")
        print("3. Install/Update Dependencies")
        print("4. Exit")
        print()
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            print("\n🚀 Starting Streamlit app at http://localhost:8501")
            print("Press Ctrl+C to stop.\n")
            subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
            
        elif choice == "2":
            print("\n🖥️  Starting CLI interface...\n")
            subprocess.run([sys.executable, "app.py"])
            
        elif choice == "3":
            print("\n📦 Installing dependencies...\n")
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            input("\nPress Enter to continue...")
            
        elif choice == "4":
            print("\nGoodbye! 👋\n")
            sys.exit(0)
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()
