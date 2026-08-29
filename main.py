import os
import sys
from dotenv import load_dotenv

from jarvis.core.assistant import JarvisAssistant

def main():
    """Run the JARVIS CLI application."""
    # Load environment variables (API keys)
    load_dotenv()

    print("Initializing JARVIS...")
    jarvis = JarvisAssistant()

    print("\nJARVIS is online. Type 'exit' or 'quit' to shut down.")
    print("-" * 50)

    while True:
        try:
            user_input = input("\nYou: ")

            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("JARVIS: Shutting down. Goodbye!")
                break

            response = jarvis.process_command(user_input)
            print(f"JARVIS: {response}")

        except KeyboardInterrupt:
            print("\nJARVIS: Shutting down. Goodbye!")
            break
        except Exception as e:
            print(f"JARVIS: An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
