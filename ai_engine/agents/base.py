from abc import ABC, abstractmethod
from typing import Any
from ai_engine.llm.factory import get_chat_model
from ai_engine.orchestrator.routing import BizIntelState


class BaseBizIntelAgent(ABC):
    name: str = "base_agent"

    def __init__(self, temperature: float = 0.2) -> None:
        self.llm = get_chat_model(temperature=temperature)

    @abstractmethod
    def execute(self, state: BizIntelState) -> dict[str, Any]:
        """Return a partial BizIntelState update."""
        raise NotImplementedError