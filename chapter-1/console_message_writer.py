from message_writer import MessageWriter

class ConsoleMessageWriter(MessageWriter):
    def write(self, message: str) -> None:
        print(message)