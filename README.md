# Time Series Visualizer

This project is a freeCodeCamp-style Python visualization task for page view data.

## Setup

1. Create a virtual environment (optional but recommended):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

Run the main script:

```powershell
python main.py
```

This generates:
- `line_plot.png`
- `bar_plot.png`
- `box_plot.png`

## Tests

```powershell
python -m pytest -q test_time_series_visualizer.py
```

## Description

- `time_series_visualizer.py`:
  - `_load_and_clean_data()` fetches and cleans page view data
  - `draw_line_plot()` saves `line_plot.png`
  - `draw_bar_plot()` saves `bar_plot.png`
  - `draw_box_plot()` saves `box_plot.png`

- `main.py`: run all three plot functions.
- `test_time_series_visualizer.py`: asserts plot names, titles, axes, and legend content.

## Data source

Uses the FreeCodeCamp boilerplate dataset:
https://raw.githubusercontent.com/freeCodeCamp/boilerplate-page-view-time-series-visualizer/master/fcc-forum-pageviews.csv
