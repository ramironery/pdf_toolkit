class PdfToolkitError(Exception):
    pass


class InvalidPathError(PdfToolkitError):
    pass


class InvalidRangeError(PdfToolkitError):
    pass


class PdfReadError(PdfToolkitError):
    pass


class PdfWriteError(PdfToolkitError):
    pass
