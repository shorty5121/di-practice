from identity import Identity

class DummyIdentity(Identity):
    def is_authenticated(self) -> bool:
        return True