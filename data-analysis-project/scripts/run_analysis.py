# This script serves as an entry point to run the data analysis process.

import sys
from src.data.load import load_data
from src.data.preprocess import preprocess_data
from src.analysis.exploratory import perform_exploratory_analysis

def main():
    # Load the data
    raw_data = load_data('data/raw/dataset.csv')  # Update with actual dataset path
    # Preprocess the data
    processed_data = preprocess_data(raw_data)
    # Perform exploratory analysis
    perform_exploratory_analysis(processed_data)

if __name__ == "__main__":
    main()