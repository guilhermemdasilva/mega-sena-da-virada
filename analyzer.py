import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
import numpy as np
from collections import Counter

def analyze_frequency(numbers):
    """Calculates the frequency of each number."""
    counts = Counter(numbers)
    df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Frequency'])
    df_counts.index.name = 'Number'
    df_counts = df_counts.sort_values(by='Frequency', ascending=False)
    return df_counts

def plot_frequency_distribution(df_counts, output_path='frequency_distribution.png'):
    """Plots the frequency distribution of drawn numbers."""
    plt.figure(figsize=(15, 8))
    sns.barplot(x=df_counts.index, y=df_counts['Frequency'], order=df_counts.index, palette="viridis")
    plt.title('Frequency Distribution of Mega da Virada Numbers')
    plt.xlabel('Number')
    plt.ylabel('Frequency')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_path)
    print(f"Plot saved to {output_path}")

def predict_next_numbers(df_full_history):
    """
    Attempts to predict numbers using Linear Regression on the cumulative frequency of each number over time.
    
    Note: This is a statistical exercise requested by the user. 
    Lottery draws are independent events, so this prediction has no real-world guarantee.
    """
    
    # We need the full history (not just Mega da Virada) to have enough data points for a meaningful regression 
    # if we want to see trends, OR we can just use Mega da Virada history if we assume it has its own 'bias'.
    # The prompt implies analyzing Mega da Virada data. Let's stick to Mega da Virada data for the trend 
    # if there are enough points (there are ~15-20 draws). That's small for ML, but we'll try.
    
    # Prepare data for regression:
    # X = Year (or Draw Index)
    # Y = Cumulative Count of each number up to that year
    
    # Actually, predicting the *next* occurrence is hard. 
    # Let's try to predict the "expected frequency" for the next draw and pick numbers that are "due" 
    # or follow a trend.
    
    # Alternative approach: Regress the count of each number against time.
    # For each number 1-60:
    #   Fit model: Count ~ Year
    #   Predict Count for Next Year
    # Sort numbers by predicted count (descending) -> Most frequent expected
    
    # However, "Regression to the mean" might imply picking less frequent numbers?
    # The user asked for "distribution... and using algorithms... predict".
    # Usually people want to know what's "hot". Let's predict the most likely high-frequency numbers.
    
    predictions = {}
    
    # We need a time-series like structure.
    # Pivot the data so we have columns 1-60 and rows as draws (years).
    # Value is 1 if drawn, 0 if not.
    
    # Identify number columns and date/year column
    number_cols = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6']
    date_col = 'Data'
    
    df_full_history['Year'] = df_full_history[date_col].dt.year
    years = df_full_history['Year'].unique()
    years.sort()
    
    # Create a DataFrame where index is Year, columns are 1-60
    # We will accumulate counts.
    
    number_counts_over_time = pd.DataFrame(0, index=years, columns=range(1, 61))
    
    cumulative_counts = {n: 0 for n in range(1, 61)}
    
    for year in years:
        draws_in_year = df_full_history[df_full_history['Year'] == year]
        for _, row in draws_in_year.iterrows():
            for col in number_cols:
                if col in row:
                    val = row[col]
                    if pd.notna(val):
                        try:
                            cumulative_counts[int(val)] += 1
                        except ValueError:
                            pass # Handle potential non-integer garbage
        
        for n in range(1, 61):
            number_counts_over_time.loc[year, n] = cumulative_counts[n]
            
    # Now perform regression for each number
    next_year = years[-1] + 1
    predicted_cumulative = {}
    
    X = years.reshape(-1, 1)
    
    for n in range(1, 61):
        y = number_counts_over_time[n].values
        model = LinearRegression()
        model.fit(X, y)
        pred = model.predict([[next_year]])[0]
        predicted_cumulative[n] = pred
        
    # Calculate the "slope" or expected increase. 
    # Actually, the predicted cumulative count isn't as useful as the slope (trend).
    # If slope is high, it appears often.
    
    # Let's just sort by the predicted cumulative value, which proxies for frequency + trend.
    
    sorted_preds = sorted(predicted_cumulative.items(), key=lambda item: item[1], reverse=True)
    
    return sorted_preds[:6]
