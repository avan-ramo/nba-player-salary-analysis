# This file contains functions and methods that are used to analyze data

import pandas as pd
import numpy as np
import os
from utils.utils import verify_directory, get_stats_columns

# Disable scientific notation for pandas and numpy
pd.options.display.float_format = '{:.4f}'.format
np.set_printoptions(suppress=True, formatter={'float_kind': '{:.4f}'.format})

stats_columns = get_stats_columns()

def calculate_correlations(data):
    correlations = {}
    for stat in stats_columns:
        if stat in data.columns:
            correlation = data[stat].corr(data["Salary"])
            correlations[stat] = correlation
    return correlations

def linear_regression_analysis(data):
    # Drop rows with NAs
    data = data[stats_columns + ["Salary"]].dropna()

    # Features (independent variables) - stats
    X = data[stats_columns].values
    # Target (dependent variable) - salary 
    y = data["Salary"].values

    # Add a column of ones to X for the intercept term
    X = np.hstack((np.ones((X.shape[0], 1)), X))

    # Compute coefficients using the Normal Equation
    theta = np.linalg.inv(X.T @ X) @ X.T @ y

    # Predictions
    y_pred = X @ theta

    # Mean squared error and R-squared values
    mse = np.mean((y - y_pred) ** 2)
    r2 = 1 - (np.sum((y - y_pred) ** 2) / np.sum((y - np.mean(y)) ** 2))

    return theta, mse, r2

def analyze_multiple_years(start_year, end_year):
    # Prepare results file in the 'results' folder
    results_dir = "results"
    verify_directory(results_dir)
    results_file = os.path.join(results_dir, "analysis_results.txt")

    with open(results_file, "w") as outfile:
        all_correlations = []
        all_thetas = []
        all_mse = []
        all_r2 = []

        for year in range(start_year, end_year + 1):
            season = f"{year-1}-{year}"
            print(f"\nProcessing season {season}...")
            outfile.write(f"\nProcessing season {season}...\n")
            file_name = f"data/processed/nba_final_stats_with_salaries_{season}.csv"

            try:
                data = pd.read_csv(file_name)

                # Calculate correlations
                correlations = calculate_correlations(data)
                all_correlations.append(correlations)

                # Linear regression analysis
                theta, mse, r2 = linear_regression_analysis(data)
                all_thetas.append(theta)
                all_mse.append(mse)
                all_r2.append(r2)

                print(f"Season {season} Results:")
                print(f"  Mean Squared Error (MSE): {mse:.2f}")
                print(f"  R-squared: {r2:.4f}")
                outfile.write(f"Season {season} Results:\n")
                outfile.write(f"  Mean Squared Error (MSE): {mse:.2f}\n")
                outfile.write(f"  R-squared: {r2:.4f}\n")
            except FileNotFoundError:
                print(f"File not found for season {season}. Skipping...")
                outfile.write(f"File not found for season {season}. Skipping...\n")
            except Exception as err:
                print(f"Error processing season {season}: {err}")
                outfile.write(f"Error processing season {season}: {err}\n")

        # Average the results for each season
        avg_correlations = pd.DataFrame(all_correlations).mean().sort_values(key=abs, ascending=False)
        avg_theta = np.mean(all_thetas, axis=0)
        avg_mse = np.mean(all_mse)
        avg_r2 = np.mean(all_r2)

        print("\nAverage Results Across All Years")
        print("Top Correlations with Salary:")
        print(avg_correlations)
        outfile.write("\nAverage Results Across All Years\n")
        outfile.write("Top Correlations with Salary:\n")
        outfile.write(f"{avg_correlations}\n")

        print("\nLearned Coefficients (Sorted):")
        feature_names = ['Intercept'] + stats_columns
        coefficients = pd.DataFrame({
            'Feature': feature_names,
            'Coefficient': avg_theta
        })

        # Sort by coefficient values (including +/- signs)
        sorted_coefficients = coefficients.sort_values(by='Coefficient', ascending=False).reset_index(drop=True)

        print(sorted_coefficients[['Feature', 'Coefficient']])
        outfile.write("\nLearned Coefficients (Sorted):\n")
        outfile.write(f"{sorted_coefficients[['Feature', 'Coefficient']]}\n")

        print(f"\nAverage Mean Squared Error (MSE): {avg_mse:.2f}")
        print(f"Average R-squared: {avg_r2:.4f}")
        outfile.write(f"\nAverage Mean Squared Error (MSE): {avg_mse:.2f}\n")
        outfile.write(f"Average R-squared: {avg_r2:.4f}\n")

analyze_multiple_years(start_year=2022, end_year=2024)