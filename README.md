# Superstore Sales Story

A narrative Jupyter notebook that walks viewers through retail sales insights with interactive and animated Plotly charts, exported as a shareable HTML file.

## Dataset

**Superstore Dataset** (Kaggle, `vivek468/superstore-dataset-final`), file `Sample - Superstore.csv`: 9,994 orders, 21 columns. https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

## Workflow

1. Load and clean the sales data (`src/data.py`)
2. Build Plotly line, bar and map figures with interactive controls (`src/figures.py`)
3. Explain each chart with markdown cells and data-driven insight text (`sales_story.ipynb`, `src/insights.py`)
4. Animate trends over time: bar and map play year by year
5. Export the executed notebook as HTML (`src/export.py`)

## Project structure

```text
superstore-sales-story/
├── data/               # Put the Kaggle CSV here
├── reports/            # Exported sales_story.html
├── src/
│   ├── config.py       # Paths and constants
│   ├── data.py         # Loading and cleaning
│   ├── geo.py          # State name to code lookup
│   ├── figures.py      # Line, animated bar and animated map figures
│   ├── insights.py     # Data-driven insight text
│   └── export.py       # Execute notebook and export HTML
├── tests/
├── sales_story.ipynb
├── pytest.ini
├── requirements.txt
└── README.md
```

## PyCharm setup

1. Open the folder in PyCharm and create a virtual environment (Settings > Project > Python Interpreter).
2. In the PyCharm terminal: `pip install -r requirements.txt`
3. Download `Sample - Superstore.csv` from Kaggle into `data/`.
4. Open `sales_story.ipynb` and run all cells, or run `jupyter lab` for a full browser view.
5. Run `pytest` to check the tests pass.

## Export HTML

```powershell
python -m src.export
```

Output: `reports/sales_story.html`. Custom paths: `python -m src.export --data "C:\path\Sample - Superstore.csv" --out "C:\path\story.html"`.

The HTML loads plotly.js and the US map shapes from a CDN, so viewers need an internet connection.

## Push to GitHub

```powershell
git init
git add .
git commit -m "Add Superstore sales story notebook"
git branch -M main
git remote add origin https://github.com/<your-username>/superstore-sales-story.git
git push -u origin main
```
