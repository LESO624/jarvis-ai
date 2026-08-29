import pytest
from nexus.core.assistant import NexusAssistant
from nexus.core.skill import Skill
from nexus.skills.basic import GreetingSkill

class MockSkill(Skill):
    def __init__(self):
        super().__init__("Mock", "A mock skill for testing")

    def can_handle(self, command: str) -> bool:
        return command == "mock_command"

    def execute(self, command: str, *args, **kwargs) -> str:
        return "mock_response"

def test_skill_base_class():
    """Test that the base Skill class raises NotImplementedError correctly."""
    skill = Skill("Test", "Test description")
    assert skill.name == "Test"
    assert skill.description == "Test description"

    with pytest.raises(NotImplementedError):
        skill.can_handle("test")

    with pytest.raises(NotImplementedError):
        skill.execute("test")

def test_greeting_skill():
    """Test the GreetingSkill logic."""
    skill = GreetingSkill()

    assert skill.can_handle("hello") is True
    assert skill.can_handle("what time is it") is True
    assert skill.can_handle("do my laundry") is False

    assert "Hello! I am Nexus" in skill.execute("hello")
    assert "The current time is" in skill.execute("what time is it")

def test_nexus_assistant_initialization():
    """Test that NexusAssistant loads skills correctly."""
    nexus = NexusAssistant()

    # Check that at least the GreetingSkill is loaded
    assert any(isinstance(skill, GreetingSkill) for skill in nexus.skills)

def test_nexus_assistant_routing():
    """Test that NexusAssistant routes commands to the right skill."""
    nexus = NexusAssistant()

    # We add a mock skill directly to ensure deterministic testing
    mock_skill = MockSkill()
    nexus.skills.insert(0, mock_skill)

    response = nexus.process_command("mock_command")
    assert response == "mock_response"

    response = nexus.process_command("")
    assert "Please provide a command." in response

    # Gemini AI catches commands > 3 length now, testing fallback.
    response = nexus.process_command("abc")
    assert "I'm sorry, I don't know how to handle that command yet." in response
