from message_writer import MessageWriter
from identity import Identity

class SecureMessageWriter(MessageWriter):
    def __init__(self, message_writer: MessageWriter, identity: Identity):
        self.message_writer = message_writer
        self.identity = identity

    def write(self, message: str) -> None:
        if self.identity.is_authenticated():
            self.message_writer.write(message)