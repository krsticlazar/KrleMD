import functools
import sys
import types
import warnings
from pathlib import Path


class _NoMagika:
    """Stand-in for magika: no content guess, so MarkItDown picks the converter by file extension."""

    def identify_stream(self, stream):
        return types.SimpleNamespace(status="skipped")


@functools.cache
def _load_markitdown():
    # magika sniffs file content with onnxruntime + numpy (~13 MB in the exe); we always convert real paths, so the extension is enough.
    sys.modules["magika"] = types.SimpleNamespace(Magika=_NoMagika)
    try:
        with warnings.catch_warnings():
            warnings.filterwarnings(
                "ignore",
                message="Couldn't find ffmpeg or avconv.*",
                category=RuntimeWarning,
            )
            from markitdown import MarkItDown

            from app.excel import ExcelConverter
    except ImportError:
        return None

    markitdown = MarkItDown()
    markitdown.register_converter(ExcelConverter())
    return markitdown


def get_markitdown_error() -> str | None:
    if _load_markitdown() is not None:
        return None

    return (
        "MarkItDown is not installed or cannot be imported. "
        'Install it from the local markitdown folder with: pip install -e "packages/markitdown[all]". '
        "See Step 2 in README.md for setup details."
    )


def convert_file(input_path: str, output_path: str) -> tuple[bool, str]:
    import_error = get_markitdown_error()
    if import_error:
        return False, import_error

    input_file = Path(input_path)
    output_file = Path(output_path)

    if not input_file.is_file():
        return False, "Input file does not exist."

    try:
        result = _load_markitdown().convert(str(input_file))
        if not (result.text_content or "").strip():
            return False, "No text could be extracted from this file."
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(result.text_content, encoding="utf-8")
        return True, ""
    except Exception as exc:
        return False, str(exc)
