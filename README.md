# System Log Analyzer & Monitoring Dashboard

A Python-based interactive dashboard for analyzing system log files, identifying errors, filtering events, and visualizing system activity.

## Features

- Upload `.log` and `.txt` files
- Categorize log events into INFO, WARNING, ERROR and CRITICAL
- Visualize log severity distribution
- Interactive event frequency charts
- Filter log entries by severity level
- Identify critical errors and system issues
- Export filtered log data as CSV

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Regular Expressions (Regex)

## Installation

1. Clone this repository.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

4. Open the local URL provided in the terminal.

## Project Structure

```text
SystemLogAnalyzer/
├── app.py
├── requirements.txt
└── README.md
```

## Application

The dashboard provides log analysis, severity-based filtering, visual summaries and CSV report downloads.

## Author

Developed as a Python-based log analysis and monitoring project.