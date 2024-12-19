# This file contains functions and methods that are used to visualize the results

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from utils.utils import verify_directory, get_stats_columns
import os

# Ensure results and images directories exist
RESULTS_DIR = "results"
IMAGES_DIR = os.path.join(RESULTS_DIR, "images")
verify_directory(RESULTS_DIR)
verify_directory(IMAGES_DIR)

# Get stats columns from utils
stats_columns = get_stats_columns()

# Top correlators (from analyze_data.py results)
top_correlators = ['PTS', 'FG', 'FGA', 'FT', '2PA']

def load_all_years(start_year, end_year):
    all_data = []
    for year in range(start_year, end_year + 1):
        file_name = os.path.join("data/processed", f"nba_final_stats_with_salaries_{year-1}-{year}.csv")
        try:
            df = pd.read_csv(file_name)
            # Add season column
            df['Season'] = f"{year-1}-{year}"  
            all_data.append(df)
        except FileNotFoundError:
            print(f"File not found: {file_name}")
    return pd.concat(all_data, ignore_index=True)

def plot_correlation_heatmap(data, stats_columns, salary_column='Salary'):
    plt.figure(figsize=(12, 8))
    correlation_matrix = data[stats_columns + [salary_column]].corr()
    sns.heatmap(correlation_matrix[[salary_column]].sort_values(by=salary_column, ascending=False), 
                annot=True, cmap='coolwarm', fmt=".2f")
    plt.title("Correlation Heatmap: Performance Stats vs Salary")
    plt.savefig(os.path.join(IMAGES_DIR, "correlation_heatmap.png"))
    plt.close()

def plot_top_correlations(data, stats_columns, salary_column='Salary', top_n=10):
    correlations = {stat: data[stat].corr(data[salary_column]) for stat in stats_columns if stat in data.columns}
    sorted_corr = sorted(correlations.items(), key=lambda x: abs(x[1]), reverse=True)[:top_n]
    features, values = zip(*sorted_corr)

    plt.figure(figsize=(10, 6))
    plt.barh(features[::-1], values[::-1], color='skyblue')
    plt.title(f"Top {top_n} Correlations with Salary")
    plt.xlabel("Correlation")
    plt.ylabel("Feature")
    plt.savefig(os.path.join(IMAGES_DIR, "top_correlations.png"))
    plt.close()

def plot_regression_lines(data, top_correlators, salary_column='Salary'):
    for feature in top_correlators:
        df = data[[feature, salary_column]].dropna()
        X = df[[feature]].values
        y = df[salary_column].values

        model = LinearRegression()
        model.fit(X, y)
        y_pred = model.predict(X)

        plt.figure(figsize=(8, 6))
        plt.scatter(X, y, color='blue', alpha=0.5, label='Actual Data')
        plt.plot(X, y_pred, color='red', linewidth=2, label='Regression Line')
        plt.title(f"{feature} vs {salary_column} (Regression Line)")
        plt.xlabel(feature)
        plt.ylabel(salary_column)
        plt.legend()
        plt.savefig(os.path.join(IMAGES_DIR, f"regression_{feature}.png"))
        plt.close()

def plot_actual_vs_predicted(data, stats_columns, salary_column='Salary'):
    clean_data = data[stats_columns + [salary_column]].dropna()
    X = clean_data[stats_columns].values
    y = clean_data[salary_column].values

    model = LinearRegression()
    model.fit(X, y)
    y_pred = model.predict(X)

    plt.figure(figsize=(8, 8))
    plt.scatter(y, y_pred, alpha=0.5, color='blue', label="Predicted vs Actual")
    plt.plot([min(y), max(y)], [min(y), max(y)], color='red', linestyle='--', label="Perfect Prediction Line")
    plt.title("Actual vs Predicted Salaries")
    plt.xlabel("Actual Salary")
    plt.ylabel("Predicted Salary")
    plt.legend()
    plt.savefig(os.path.join(IMAGES_DIR, "actual_vs_predicted.png"))
    plt.close()

def visualize_all_years(start_year, end_year):
    data = load_all_years(start_year, end_year)
    plot_correlation_heatmap(data, stats_columns, "Salary")
    plot_top_correlations(data, stats_columns, "Salary")
    plot_regression_lines(data, top_correlators, salary_column="Salary")
    plot_actual_vs_predicted(data, stats_columns, "Salary")

visualize_all_years(start_year=2022, end_year=2024)
