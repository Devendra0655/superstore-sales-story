import argparse
import logging
import os
from pathlib import Path

import nbformat
from nbconvert import HTMLExporter
from nbconvert.preprocessors import ExecutePreprocessor

from .config import HTML_OUT, KERNEL, NOTEBOOK, ROOT, TIMEOUT

log = logging.getLogger("export")


def export_html(notebook: Path, output: Path, timeout: int = TIMEOUT) -> Path:
    """Execute the notebook and save it as a standalone HTML file."""
    nb = nbformat.read(notebook, as_version=4)
    ExecutePreprocessor(timeout=timeout, kernel_name=KERNEL).preprocess(
        nb, {"metadata": {"path": str(ROOT)}}
    )
    body, _ = HTMLExporter().from_notebook_node(nb)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(body, encoding="utf-8")
    return output


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(description="Execute the notebook and export it as HTML.")
    parser.add_argument("--data", type=Path, help="Path to Sample - Superstore.csv")
    parser.add_argument("--out", type=Path, default=HTML_OUT)
    args = parser.parse_args()
    if args.data:
        os.environ["SALES_DATA"] = str(args.data)
    path = export_html(NOTEBOOK, args.out)
    log.info("Saved %s (%.1f MB)", path, path.stat().st_size / 1e6)
