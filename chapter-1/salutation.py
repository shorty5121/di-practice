from message_writer import MessageWriter

class Salutation:
    def __init__(self, writer: MessageWriter):
        self.writer = writer

    def exclaim(self) -> None:
        self.writer.write("Hello, world!")