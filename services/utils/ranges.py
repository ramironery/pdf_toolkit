from __future__ import annotations

from domain.errors import InvalidRangeError
from domain.models import PageRange


def _parse_int(value: str) -> int:
    try:
        return int(value)
    except ValueError as exc:
        raise InvalidRangeError(f"Valor invalido no intervalo: '{value}'") from exc


def parse_ranges(raw_input: str, total_pages: int) -> list[PageRange]:
    if total_pages < 1:
        raise InvalidRangeError("Total de páginas inválido")

    cleaned = raw_input.replace(" ", "")
    if not cleaned:
        raise InvalidRangeError("Informe ao menos um intervalo")

    ranges: list[PageRange] = []
    for part in cleaned.split(","):
        if not part:
            raise InvalidRangeError("Intervalo vazio encontrado")

        if "-" in part:
            start_raw, end_raw = part.split("-", 1)
            if not start_raw or not end_raw:
                raise InvalidRangeError(f"Intervalo inválido: '{part}'")
            start = _parse_int(start_raw)
            end = _parse_int(end_raw)
        else:
            start = _parse_int(part)
            end = start

        try:
            page_range = PageRange(start=start, end=end)
        except ValueError as exc:
            raise InvalidRangeError(str(exc)) from exc

        if page_range.end > total_pages:
            raise InvalidRangeError(
                f"Intervalo excede total de páginas ({total_pages})"
            )

        ranges.append(page_range)

    return ranges
