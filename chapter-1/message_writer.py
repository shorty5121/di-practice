from abc import abstractmethod, ABC


class MessageWriter(ABC):
    @abstractmethod
    def write(self, message: str) -> None:
        pass