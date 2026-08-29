# JARVIS AI Assistant

A personal AI assistant built with a modular, extensible architecture.
Currently, JARVIS is in its initial stage, laying the foundation for future capabilities such as voice input/output, conversational AI, system commands, application launching, web search, memory, and tool/function calling.

## Architecture

The project is structured around a central coordinator and dynamic skills loading:

- **`jarvis/core/assistant.py`**: The `JarvisAssistant` class coordinates the application. It dynamically discovers and loads all skills available in the `jarvis/skills` module.
- **`jarvis/core/skill.py`**: The abstract `Skill` base class. Any new capability added to JARVIS should inherit from this class, implement `can_handle()` to define what commands it responds to, and `execute()` to perform the logic.
- **`jarvis/skills/`**: The directory where all specific capabilities reside.
- **`main.py`**: The main entry point to start the CLI application.

## Prerequisites

- Python 3.8 or higher.

## Installation

1. **Clone the repository** (if applicable).
2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

## Configuration

JARVIS uses environment variables for secure management of API keys and configuration.

1. Copy the example environment file:

   ```bash
   cp .env.example .env
   ```

2. Open the `.env` file and add your API keys (e.g., OpenAI, Anthropic, Weather API, etc.) as they become necessary for new skills.

## Running JARVIS

To start the minimal CLI application:

```bash
python main.py
```

You can type commands like "hello" or "what time is it" to interact with the current basic skill. Type "exit" or "quit" to stop the application.

## Adding New Capabilities (Skills)

To add a new capability:
1. Create a new Python file in the `jarvis/skills/` directory (e.g., `jarvis/skills/weather.py`).
2. Define a class that inherits from `jarvis.core.skill.Skill`.
3. Implement the `can_handle(self, command: str) -> bool` and `execute(self, command: str, *args, **kwargs) -> str` methods.
4. Restart the application. JARVIS will automatically discover and load your new skill.
