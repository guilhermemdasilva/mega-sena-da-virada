# Mega-Sena Analysis Implementation Plan

## Goal Description
Create a Python-based project to download, process, and analyze Mega-Sena da Virada results. The project will visualize number frequency distributions and attempt a prediction using statistical methods (Linear Regression) as requested, despite the independent nature of lottery draws.

## User Review Required
- **Data Source**: I will use the manually provided `mega_virada_data.csv` as the data source.
- **Prediction Logic**: The user requested Linear Regression/Normal Distribution assumption. I will implement this, but add a disclaimer that lottery numbers are random.

## Proposed Changes

### Project Structure
- `main.py`: Entry point.
- `data_manager.py`: Handles downloading and parsing data.
- `analyzer.py`: Handles statistical analysis and visualization.
- `requirements.txt`: Dependencies.

### Dependencies
- `pandas`: Data manipulation.
- `matplotlib` / `seaborn`: Visualization.
- `scikit-learn`: Regression model.

### Implementation Details

- **Data Loading**: Use manually provided data for "Mega da Virada" (2009-2024) as the online source is outdated. Create `mega_virada_data.csv`.
- **Visualization**: Bar chart of number frequencies.
- **Prediction**: Linear Regression on the frequency of numbers over time (or simple frequency-based probability, as "predicting" the next draw based on regression of past draws is statistically invalid but requested). I will try to fit a model to predict the *probability* of each number appearing based on its history.

## Verification Plan

### Automated Tests
- Run `main.py` and verify it generates:
    - A dataset file (CSV/JSON).
    - A visualization image (PNG).
    - Console output with prediction results.

### Manual Verification
- Check if the downloaded data matches official results for recent years.
- Inspect the generated graph for correctness.
