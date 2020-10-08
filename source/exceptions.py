

class ExceptionWithMessage(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class APINotFoundException(ExceptionWithMessage):
    pass


class DTypeMismatchError(ExceptionWithMessage):
    pass


class STypeMismatchError(ExceptionWithMessage):
    pass
