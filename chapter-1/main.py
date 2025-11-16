from console_message_writer import ConsoleMessageWriter
from message_writer import MessageWriter
from salutation import Salutation
from dummy_identity import DummyIdentity
from identity import Identity
from secure_message_writer import SecureMessageWriter

def main():
    writer: MessageWriter = ConsoleMessageWriter()
    identity: Identity = DummyIdentity()
    secure_writer: MessageWriter = SecureMessageWriter(writer, identity)
    salutation = Salutation(writer)
    salutation.exclaim()

if __name__ == "__main__":
    main()