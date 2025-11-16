from console_message_writer import ConsoleMessageWriter
from message_writer import MessageWriter
from salutation import Salutation

def main():
    writer: MessageWriter = ConsoleMessageWriter()
    salutation = Salutation(writer)
    salutation.exclaim()

if __name__ == "__main__":
    main()