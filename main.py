import os
import sys
from dotenv import load_dotenv

from nexus.core.assistant import NexusAssistant

def main():
    """Run the Nexus CLI application."""
    # Load environment variables (API keys)
    load_dotenv()

    print("Initializing Nexus...")
    nexus = NexusAssistant()

    print("\nNexus is online. Type 'exit' or 'quit' to shut down.")
    print("-" * 50)

    while True:
        try:
            user_input = input("\nYou: ")

            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("Nexus: Shutting down. Goodbye!")
                break

            response = nexus.process_command(user_input)
            print(f"Nexus: {response}")

        except KeyboardInterrupt:
            print("\nNexus: Shutting down. Goodbye!")
            break
        except Exception as e:
            print(f"Nexus: An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
