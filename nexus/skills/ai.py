import os
from google import genai
from nexus.core.skill import Skill

class GeminiAISkill(Skill):
    """A skill that uses Google Gemini AI to answer general questions."""

    def __init__(self):
        super().__init__(
            name="GeminiAI",
            description="Answers general questions using Google Gemini AI."
        )
        self.api_key = os.getenv("GEMINI_API_KEY")
        if self.api_key:
            self.client = genai.Client(api_key=self.api_key)
            self.model_name = 'gemini-1.5-flash'
        else:
            self.client = None

    def can_handle(self, command: str) -> bool:
        # Fallback skill: we handle anything that has some text
        # In a real app, this might be routed as a default if no other skill matches.
        # For our simple loop, we'll assume it handles anything with > 3 chars
        # except known commands. We can refine this later.
        return len(command.strip()) > 3

    def execute(self, command: str, *args, **kwargs) -> str:
        if not self.api_key or not self.client:
            return "Google Gemini API key not found. Please configure GEMINI_API_KEY in the .env file."

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=command
            )
            return response.text
        except Exception as e:
            # Handle rate limits, timeouts, authentication errors etc.
            return f"Error communicating with Google Gemini API: {str(e)}"
