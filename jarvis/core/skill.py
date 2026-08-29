class Skill:
    """
    Base class for all JARVIS skills.
    Any new capability should inherit from this class.
    """

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    def can_handle(self, command: str) -> bool:
        """
        Check if this skill can handle the given command.
        """
        raise NotImplementedError("Skills must implement can_handle method")

    def execute(self, command: str, *args, **kwargs) -> str:
        """
        Execute the skill's action based on the command.
        Returns a response string.
        """
        raise NotImplementedError("Skills must implement execute method")
