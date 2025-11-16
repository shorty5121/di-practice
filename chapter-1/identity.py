from abc import ABC, abstractmethod
class Identity(ABC):
    @abstractmethod
    def is_authenticated(self) -> bool:
        pass