import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = Path(os.environ.get("SALES_DATA", ROOT / "data" / "Sample - Superstore.csv"))
NOTEBOOK = ROOT / "sales_story.ipynb"
HTML_OUT = ROOT / "reports" / "sales_story.html"
TEMPLATE = "plotly_white"
KERNEL = "python3"
TIMEOUT = 600
