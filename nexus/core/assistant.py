import importlib
import inspect
import pkgutil
from typing import List, Optional

from nexus.core.skill import Skill
import nexus.skills


class NexusAssistant:
    """
    The central coordinator for Nexus.
    Manages skills and routes commands.
    """

    def __init__(self):
        self.skills: List[Skill] = []
        self.name = "Nexus"
        self._load_skills()

    def _load_skills(self):
        """
        Dynamically load all skills from the nexus.skills package.
        """
        package = nexus.skills

        fallback_skills = []

        for _, module_name, _ in pkgutil.iter_modules(package.__path__):
            module = importlib.import_module(f"nexus.skills.{module_name}")

            for _, obj in inspect.getmembers(module, inspect.isclass):
                if issubclass(obj, Skill) and obj != Skill:
                    skill_instance = obj()
                    if skill_instance.name == "GeminiAI":
                        fallback_skills.append(skill_instance)
                    else:
                        self.register_skill(skill_instance)

        # Register fallback skills last so they don't intercept other commands
        for skill in fallback_skills:
            self.register_skill(skill)

    def register_skill(self, skill: Skill):
        """Register a new skill with Nexus."""
        self.skills.append(skill)
        print(f"Loaded skill: {skill.name}")

    def process_command(self, command: str) -> str:
        """
        Process a user command by finding the appropriate skill.
        """
        command = command.strip().lower()

        if not command:
            return "Please provide a command."

        for skill in self.skills:
            if skill.can_handle(command):
                try:
                    return skill.execute(command)
                except Exception as e:
                    return f"Error executing {skill.name}: {str(e)}"

        return "I'm sorry, I don't know how to handle that command yet."
