import importlib
import inspect
import pkgutil
from typing import List, Optional

from jarvis.core.skill import Skill
import jarvis.skills


class JarvisAssistant:
    """
    The central coordinator for JARVIS.
    Manages skills and routes commands.
    """

    def __init__(self):
        self.skills: List[Skill] = []
        self.name = "JARVIS"
        self._load_skills()

    def _load_skills(self):
        """
        Dynamically load all skills from the jarvis.skills package.
        """
        package = jarvis.skills

        for _, module_name, _ in pkgutil.iter_modules(package.__path__):
            module = importlib.import_module(f"jarvis.skills.{module_name}")

            for _, obj in inspect.getmembers(module, inspect.isclass):
                if issubclass(obj, Skill) and obj != Skill:
                    self.register_skill(obj())

    def register_skill(self, skill: Skill):
        """Register a new skill with JARVIS."""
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
