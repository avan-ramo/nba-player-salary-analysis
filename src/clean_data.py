# This file contains functions and methods that are used to clean and preprocess your raw data
import os
import pandas as pd
from utils.utils import verify_directory, fuzzy_match, clean_player_name, get_team_mapping

# File paths
PROCESSED_DATA_PATH = "data/processed"
RAW_DATA_PATH = "data/raw"

verify_directory(PROCESSED_DATA_PATH)

def clean_bball_ref_file(file_path, player_col="Player", team_col="Team"):
    df = pd.read_csv(file_path)
    df[player_col] = df[player_col].apply(clean_player_name)  # Use the utility function
    
    # Removing 'League Average', not needed
    df = df[df[player_col] != 'League Average']
    
    # Retain only '2TM', '3TM', or '4TM' for duplicates (covers full data for player)
    duplicates = df[df.duplicated(subset=[player_col], keep=False)]
    filtered_duplicates = duplicates[duplicates[team_col].isin(['2TM', '3TM', '4TM'])]
    non_duplicates = df.drop_duplicates(subset=[player_col], keep=False)
    
    cleaned_bball_ref_df = pd.concat([filtered_duplicates, non_duplicates], ignore_index=True)
    return cleaned_bball_ref_df


def merge_bball_ref_files(per_game_file, advanced_file, season_year):
    per_game_df = clean_bball_ref_file(per_game_file)
    advanced_df = clean_bball_ref_file(advanced_file)
    
    # Remove overlapping columns (except for player)
    overlapping_columns = set(per_game_df.columns).intersection(set(advanced_df.columns)) - {'Player'}
    advanced_df = advanced_df.drop(columns=overlapping_columns)
    
    # Merge dataframe on player name
    merged_df = pd.merge(
        per_game_df, advanced_df, 
        on="Player", how="inner"
    )

    # Save to processed folder
    filename = os.path.join(PROCESSED_DATA_PATH, f'nba_merged_stats_{season_year-1}-{season_year}.csv')
    merged_df.to_csv(filename, index=False)
    print(f"Merged data for season {season_year-1}-{season_year} saved to {filename}")
    
    return merged_df


def process_all_seasons(start_year, end_year):
    for year in range(start_year, end_year + 1):
        print(f"Processing season {year-1}-{year}...")
        per_game_file = os.path.join("data/raw", f"nba_player_per_game_stats_{year-1}-{year}.csv")
        advanced_file = os.path.join("data/raw", f"nba_player_advanced_stats_{year-1}-{year}.csv")
        
        try:
            merge_bball_ref_files(per_game_file, advanced_file, year)
        except FileNotFoundError as err:
            print(f"File not found for season {year-1}-{year}: {err}")
        except Exception as err:
            print(f"An error occurred while processing season {year-1}-{year}: {err}")


def merge_with_salaries(start_year, end_year):

    team_mapping = get_team_mapping()
    
    for year in range(start_year, end_year + 1):
        print(f"Merging stats with salaries for season {year-1}-{year}...")
        try:
            merged_stats_file = os.path.join(PROCESSED_DATA_PATH, f"nba_merged_stats_{year-1}-{year}.csv")
            salary_file = os.path.join(RAW_DATA_PATH, f"nba_player_salaries_{year-1}-{year}.csv")
            output_file = os.path.join(PROCESSED_DATA_PATH, f"nba_final_stats_with_salaries_{year-1}-{year}.csv")

            stats_df = pd.read_csv(merged_stats_file)
            salary_df = pd.read_csv(salary_file)

            # Rename columns in the salary file to align with stats file
            salary_df.rename(columns={"NAME": "Player", "SALARY": "Salary"}, inplace=True)

            # Map team names in salary file
            salary_df['Team'] = salary_df['TEAM'].apply(lambda x: team_mapping.get(x))

            # Fuzzy matching for player names
            matched_players = []
            for _, stats_row in stats_df.iterrows():
                player_name = stats_row['Player']
                player_team = stats_row['Team']

                potential_matches = salary_df[salary_df['Team'] == player_team]
                match = fuzzy_match(player_name, potential_matches['Player'].tolist())

                matched_players.append((player_name, match, player_team))

            # Create a DataFrame for matched players
            matched_df = pd.DataFrame(matched_players, columns=['Stats_Player', 'Matched_Player', 'Team'])

            # Merge datasets
            stats_df = stats_df.merge(matched_df, left_on='Player', right_on='Stats_Player')
            merged_df = stats_df.merge(salary_df, left_on='Matched_Player', right_on='Player', how='inner')

            # Drop unnecessary columns
            columns_to_drop = ['Player_x', 'Team_x', 'Team_y', 'Team', 'Player_y', 'Stats_Player', 'RK']
            merged_df.drop(columns=columns_to_drop, inplace=True)

            # Reorder and rename columns
            column_order = ['Matched_Player', 'TEAM', 'Salary'] + [
                col for col in merged_df.columns if col not in ['Matched_Player', 'TEAM', 'Salary']
            ]
            merged_df = merged_df[column_order]
            merged_df.rename(columns={'Matched_Player': 'Player', 'TEAM': 'Team'}, inplace=True)

            # Save the final dataset
            merged_df.to_csv(output_file, index=False)
            print(f"Merged file saved to {output_file}")
        except FileNotFoundError as err:
            print(f"File not found for season {year-1}-{year}: {err}")
        except Exception as err:
            print(f"Error while merging stats with salaries for season {year-1}-{year}: {err}")




process_all_seasons(start_year=2022, end_year=2024)
merge_with_salaries(start_year=2022, end_year=2024)
