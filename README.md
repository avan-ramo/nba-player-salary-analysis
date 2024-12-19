[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/7A__rrid)
[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=17117653&assignment_repo_type=AssignmentRepo)
# final-project-template

Please read the following instructions to run this project.

1. Files to run:

    a. `get_data.py` - This file will acquire the raw data saved in 'data/raw' directory path. There should be a total of 
        9 CSV files (3 for each year: per-game stats, advanced stats, and salary) after running this. The terminal will display that the websites are being scraped as well as error message if unable to.

    b. `clean_data.py` - This file is used to clean and merge the data from the 'data/raw' directory path. The statistical data
        is first merged followed by merging this with the salaries. There will be a total of 6 CSV files after running and will display that the files were merged in the terminal.

    a. `analyze_data.py` - This is the file analyze the data from the processed folder, in particular the 3 fully merged files.
        The results will be displayed in the terminal as well as stored into 'analysis_results.txt' file within the 'results' folder.

    b. `visualize_results.py` - This file will output plots as .png files stored in the 'results' folder to more clearly 
        visualize the results of the analysis.

2. Instructions

    i. Clone the repository onto a local machine

    ii. Install the required dependencies listed in requirements.txt using:
            
            pip install -r requirements.txt

    iii. Run each script in the order provided in the files to run

            1. `get_data.py`
            2. `clean_data.py`
            3. `analyze_data.py`
            4. `visualize_results.py`

3. Folder Structure

    - data
        - processed
            - nba_final_stats_with_salaries_2021-2022.CSV
            - nba_final_stats_with_salaries_2022-2023.CSV
            - nba_final_stats_with_salaries_2023-2024.CSV
            - nba_merged_stats_2021-2022.CSV
            - nba_merged_stats_2022-2023.CSV
            - nba_merged_stats_2023-2024.CSV

        - raw
            - nba_player_advanced_stats_2021-2022.CSV
            - nba_player_advanced_stats_2022-2023.CSV
            - nba_player_advanced_stats_2023-2024.CSV
            - nba_player_per_game_stats_2021-2022.CSV
            - nba_player_per_game_stats_2022-2023.CSV
            - nba_player_per_game_stats_2023-2024.CSV
            - nba_player_salaries_2021-2022.CSV
            - nba_player_salaries_2022-2023.CSV
            - nba_player_salaries_2023-2024.CSV

    - results
        - images
            - actual_vs_predicted.png
            - correlation_heatmap.png
            - regression_2PA.png
            - regression_FG.png
            - regression_FGA.png
            - regression_FT.png
            - regression_PTS.png
            - top_correlations.png

        - analysis_results.txt
        - final_report.pdf
        - report_template.pdf

    - src
        - utils
            -utils.py
        
        - get_data.py
        - clean_data.py
        - analyze_data.py
        - visualize_results.py

    - .gitignore

    - README.md

    - requirements.txt
