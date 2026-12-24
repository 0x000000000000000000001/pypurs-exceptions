# pypurs: raw
import traceback


class _PsError(Exception):
    def __init__(self, msg: str, name: str = "Error", cause=None):
        super().__init__(msg)
        self.ps_message = msg
        self.ps_name = name
        self.ps_cause = cause
        self.ps_stack = "".join(traceback.format_stack()[:-1]) + f"{name}: {msg}\n"

    def __str__(self) -> str:
        return f"{self.ps_name}: {self.ps_message}" if self.ps_message else self.ps_name


def showErrorImpl(err):
    stack = getattr(err, "ps_stack", None)
    if stack:
        return stack
    return str(err)


def error(msg):
    return _PsError(msg)


def errorWithCause(msg):
    def _g(cause):
        return _PsError(msg, cause=cause)

    return _g


def errorWithName(msg):
    def _g(err_name):
        return _PsError(msg, name=err_name)

    return _g


def message(e):
    m = getattr(e, "ps_message", None)
    if m is not None:
        return m
    if getattr(e, "args", None):
        return str(e.args[0])
    return str(e)


def name(e):
    n = getattr(e, "ps_name", None)
    if n:
        return n
    return "Error"


def stackImpl(just):
    def _g1(nothing):
        def _g2(e):
            st = getattr(e, "ps_stack", None)
            if st:
                return just(st)
            if getattr(e, "__traceback__", None) is not None:
                return just("".join(traceback.format_exception(type(e), e, e.__traceback__)))
            return nothing

        return _g2

    return _g1


def throwException(e):
    def _eff():
        raise e

    return _eff


def catchException(c):
    def _g(t):
        def _eff():
            try:
                return t()
            except Exception as exc:
                return c(exc)()

        return _eff

    return _g
