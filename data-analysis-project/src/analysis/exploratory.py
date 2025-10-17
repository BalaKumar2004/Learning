def perform_exploratory_analysis(data):
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns

    # Display basic information about the dataset
    print("Dataset Information:")
    print(data.info())
    
    # Display summary statistics
    print("\nSummary Statistics:")
    print(data.describe())

    # Visualize the distribution of numerical features
    numerical_features = data.select_dtypes(include=['float64', 'int64']).columns
    for feature in numerical_features:
        plt.figure(figsize=(10, 6))
        sns.histplot(data[feature], bins=30, kde=True)
        plt.title(f'Distribution of {feature}')
        plt.xlabel(feature)
        plt.ylabel('Frequency')
        plt.show()

    # Visualize correlations between numerical features
    plt.figure(figsize=(12, 8))
    correlation_matrix = data.corr()
    sns.heatmap(correlation_matrix, annot=True, fmt=".2f", cmap='coolwarm', square=True)
    plt.title('Correlation Matrix')
    plt.show()