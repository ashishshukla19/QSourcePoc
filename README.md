# QSource PoC Demo (Python)

This project demonstrates **Use Case #3: Personalized Executive Summaries** using a Python-based CLI tool.

## Features
- **Data Fetching**: Loads mock Sales, Inventory, and KPI data from CSV files.
- **Aggregation**: Merges datasets to calculate real-world metrics (Revenue, Margin, Profit).
- **AI Insights**: Rule-based logic to simulate AI generating narratives and alerts.
- **Reporting**: Generates a beautiful terminal output and a Markdown report file.

## Prerequisites
- Python 3.8+
- Dependencies: `pandas`, `rich`, `tabulate`

## Setup & Run

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Demo**:
    ```bash
    python main.py
    ```

3.  **Check Output**:
    - View the colorful dashboard in your terminal.
    - Check the generated file: `weekly_executive_summary.md`
