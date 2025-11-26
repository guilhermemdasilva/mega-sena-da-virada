# Mega-Sena da Virada Analysis

This project analyzes historical data from the "Mega-Sena da Virada" lottery draws (2009-2024). It uses manually verified data, visualizes number frequencies, and attempts a statistical prediction.

## Results

### Frequency Distribution
The following chart shows the frequency of each number drawn in the history of Mega da Virada:

![Frequency Distribution](frequency_distribution.png)

### Prediction
Using a Linear Regression model on the frequency trends of each number, the following numbers are predicted for the next draw (based on statistical likelihood of high frequency):

**Predicted Numbers:** `10, 5, 36, 33, 20, 3`

> [!WARNING]
> **Disclaimer**: Lottery draws are independent random events. This prediction is a statistical exercise based on past frequency trends and does not guarantee any future result.

## Implementation Details
- **Data Source**: Manually provided data (`mega_virada_data.csv`).
- **Analysis**: Calculated frequency of each number (1-60).
- **Prediction**: Fitted a Linear Regression model to the cumulative count of each number over the years to estimate the "hottest" numbers.

## How to Run
1. Ensure dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the script:
   ```bash
   python main.py
   ```
