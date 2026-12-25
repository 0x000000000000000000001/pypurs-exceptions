import traceback


class _PsError(Exception):
    def __init__(self, msg: str, name: str = "Error", cause=None):
        super().__init__(msg)
        self.ps_message = msg
        self.ps_name = name
        self.ps_cause = cause

    def __str__(self) -> str:
        return f"{self.ps_name}: {self.ps_message}" if self.ps_message else self.ps_name


def showErrorImpl(err):
    tb = getattr(err, "__traceback__", None)
    if tb is not None:
        return "".join(traceback.format_exception(type(err), err, tb))
    return str(err)


def error(msg):
    return _PsError(msg)


def errorWithCause(msg, cause):
    return _PsError(msg, cause=cause)


def errorWithName(msg, err_name):
    return _PsError(msg, name=err_name)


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


def stackImpl(just, nothing, e):
    tb = getattr(e, "__traceback__", None)
    if tb is not None:
        return just("".join(traceback.format_exception(type(e), e, tb)))
    return nothing


def throwException(e):
    raise e


def catchException(c, t):
    try:
        return t()
    except Exception as exc:
        return c(exc)()
