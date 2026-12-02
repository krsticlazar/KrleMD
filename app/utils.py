import subprocess
from pathlib import Path


def get_output_path(input_path: str, output_dir: str | None = None) -> str:
    input_file = Path(input_path)
    target_dir = Path(output_dir) if output_dir else input_file.parent
    return str(target_dir / f"{input_file.stem}.md")


def open_file_in_explorer(path: str) -> None:
    target = Path(path).resolve()

    if target.is_file():
        # One string on purpose: a list makes Python quote the whole "/select,..." when the path has spaces, and Explorer then opens Documents.
        subprocess.Popen(f'explorer.exe /select,"{target}"')
    else:
        folder = target if target.is_dir() else target.parent
        subprocess.Popen(["explorer.exe", str(folder)])
