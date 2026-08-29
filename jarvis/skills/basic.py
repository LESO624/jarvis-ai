import datetime
from jarvis.core.skill import Skill

class GreetingSkill(Skill):
    """A basic skill that handles greetings and time reporting."""

    def __init__(self):
        super().__init__(
            name="Greeting",
            description="Handles basic greetings and tells the current time."
        )
        self.greeting_keywords = ["hello", "hi", "hey", "greetings"]
        self.time_keywords = ["time", "what time is it"]

    def can_handle(self, command: str) -> bool:
        command = command.lower()
        return any(keyword in command for keyword in self.greeting_keywords + self.time_keywords)

    def execute(self, command: str, *args, **kwargs) -> str:
        command = command.lower()

        if any(keyword in command for keyword in self.time_keywords):
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."

        return "Hello! I am JARVIS. How can I assist you today?"
