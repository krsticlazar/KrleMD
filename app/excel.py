"""XLSX/XLS to Markdown tables with openpyxl/xlrd directly, so the exe ships without pandas and numpy."""

from typing import Any, BinaryIO

from markitdown import DocumentConverter, DocumentConverterResult, StreamInfo


def _cell(value) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)  # xlrd returns every number as float
    return str(value).replace("|", "\\|").replace("\r", "").replace("\n", " ")


def sheet_to_markdown(name: str, rows) -> str:
    rows = [[_cell(v) for v in row] for row in rows]
    rows = [row for row in rows if any(row)]
    if not rows:
        return f"## {name}"

    width = max(map(len, rows))
    rows = [row + [""] * (width - len(row)) for row in rows]
    lines = [f"## {name}", "| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width]
    lines += ["| " + " | ".join(row) + " |" for row in rows[1:]]
    return "\n".join(lines)


def xls_rows(sheet, datemode: int):
    """xlrd stores dates, booleans and errors as plain numbers; turn them back into what Excel shows."""
    import xlrd

    for i in range(sheet.nrows):
        row = []
        for value, cell_type in zip(sheet.row_values(i), sheet.row_types(i)):
            if cell_type == xlrd.XL_CELL_DATE:
                value = xlrd.xldate_as_datetime(value, datemode)
            elif cell_type == xlrd.XL_CELL_BOOLEAN:
                value = bool(value)
            elif cell_type == xlrd.XL_CELL_ERROR:
                value = xlrd.error_text_from_code.get(value, "#ERR")
            row.append(value)
        yield row


class ExcelConverter(DocumentConverter):
    def accepts(self, file_stream: BinaryIO, stream_info: StreamInfo, **kwargs: Any) -> bool:
        return (stream_info.extension or "").lower() in (".xlsx", ".xls")

    def convert(self, file_stream: BinaryIO, stream_info: StreamInfo, **kwargs: Any) -> DocumentConverterResult:
        if stream_info.extension.lower() == ".xlsx":
            import openpyxl

            workbook = openpyxl.load_workbook(file_stream, read_only=True, data_only=True)
            try:
                parts = []
                for ws in workbook.worksheets:
                    ws.reset_dimensions()  # read-only mode trusts the size stored in the file, which some exporters get wrong
                    parts.append(sheet_to_markdown(ws.title, ws.iter_rows(values_only=True)))
            finally:
                workbook.close()
        else:
            import xlrd

            book = xlrd.open_workbook(file_contents=file_stream.read())
            parts = [sheet_to_markdown(s.name, xls_rows(s, book.datemode)) for s in book.sheets()]

        return DocumentConverterResult(markdown="\n\n".join(parts))
