import data_manager
import analyzer
import pandas as pd
import sys

def main():
    print("Starting Mega-Sena da Virada Analysis...")
    
    # 1. Load Data
    df = data_manager.load_data()
    if df is None:
        print("Failed to load data.")
        sys.exit(1)
        
    print(f"Total draws loaded: {len(df)}")
    
    # 3. Filter for Mega da Virada
    mega_virada_df = data_manager.preprocess_data(df)
    if mega_virada_df is None or len(mega_virada_df) == 0:
        print("No Mega da Virada draws found or error in filtering.")
        # Fallback for debugging: print columns
        print("Columns found:", df.columns)
        sys.exit(1)
        
    print(f"Mega da Virada draws found: {len(mega_virada_df)}")
    
    # 4. Analyze Frequency
    all_numbers = data_manager.get_all_numbers(mega_virada_df)
    freq_df = analyzer.analyze_frequency(all_numbers)
    
    print("\nTop 10 Most Frequent Numbers in Mega da Virada:")
    print(freq_df.head(10))
    
    # 5. Visualize
    analyzer.plot_frequency_distribution(freq_df)
    
    # 6. Predict
    print("\nPredicting numbers for this year (Statistical Estimation)...")
    # We use the Mega da Virada history for prediction
    predicted = analyzer.predict_next_numbers(mega_virada_df)
    
    print("\nPredicted numbers (based on Linear Regression of frequency trends):")
    print([int(n) for n, val in predicted])
    print("\nDisclaimer: This is a statistical model based on past frequency. Lottery draws are independent random events.")

if __name__ == "__main__":
    main()
