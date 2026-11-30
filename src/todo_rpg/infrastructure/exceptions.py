class InfrastructureError(Exception):
    pass


class SessionStorageError(InfrastructureError):
    pass


class SessionWithoutTTLError(SessionStorageError):
    pass


class SessionConcurrencyError(SessionStorageError):
    pass
