
class TontineError(Exception):
    pass


class LigneInvalideError(TontineError):
    pass


class DateInvalideError(TontineError):
    pass


class MembreInconnuError(TontineError):
    pass


class MontantInvalideError(TontineError):
    pass


class CotisationEnDoubleError(TontineError):
    pass
