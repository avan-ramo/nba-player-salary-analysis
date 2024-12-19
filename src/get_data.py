import requests
from bs4 import BeautifulSoup
import pandas as pd
from io import StringIO
import os
from utils.utils import verify_directory

verify_directory("data/raw")

def scrape_nba_salaries(year, max_page=15):
    base_url = f"https://www.espn.com/nba/salaries/_/year/{year}/page/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:115.0) Gecko/20100101 Firefox/115.0"
    }

    all_data = []
    expected_columns = ["RK", "NAME", "TEAM", "SALARY"]

    for page_number in range(1, max_page + 1):
        url = base_url + str(page_number)
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            print(f"Successfully fetched page {page_number} for year {year}")
        else:
            print(f"Failed to retrieve page {page_number} for year {year}. Status code: {response.status_code}")
            continue

        html_content = StringIO(response.text)
        tables = pd.read_html(html_content)

        if tables:
            salary_table = tables[0]
            salary_table.columns = expected_columns  
            all_data.append(salary_table)
        else:
            print(f"No table found on page {page_number} for year {year}.")

    if all_data:
        salaries_df = pd.concat(all_data, ignore_index=True)
        salaries_df = salaries_df[~salaries_df["RK"].astype(str).str.contains("RK", na=False)]
        salaries_df["NAME"] = salaries_df["NAME"].str.split(',').str[0].str.strip()
        salaries_df["SALARY"] = salaries_df["SALARY"].replace({r'\$': '', ',': ''}, regex=True).astype(float)

        filename = os.path.join("data/raw", f'nba_player_salaries_{year-1}-{year}.csv')
        salaries_df.to_csv(filename, index=False)
        print(f"Salaries data for {year-1}-{year} saved to {filename}")
    else:
        print(f"No salary data collected for year {year}.")



def scrape_nba_per_game_stats(year):
    base_url = f"https://www.basketball-reference.com/leagues/NBA_{year}_per_game.html"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:115.0) Gecko/20100101 Firefox/115.0"
    }

    response = requests.get(base_url, headers=headers)
    if response.status_code == 200:
        print(f"Successfully fetched per-game stats for year {year}")
    else:
        print(f"Failed to retrieve per-game stats for year {year}. Status code: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", {"class": "stats_table"})

    if not table:
        print(f"No per-game stats table found for year {year}.")
        return

    headers = [header.text.strip() for header in table.find("thead").find_all("th")]
    all_data = []
    rows = table.find("tbody").find_all("tr")
    for row in rows:
        cols = [col.text.strip() for col in row.find_all("td")]
        if cols:
            all_data.append(cols)

    stats_df = pd.DataFrame(all_data, columns=headers[1:])
    filename = os.path.join("data/raw", f'nba_player_per_game_stats_{year-1}-{year}.csv')
    stats_df.to_csv(filename, index=False)
    print(f"Per-game stats for {year-1}-{year} saved to {filename}")



def scrape_nba_advanced_stats(year):
    base_url = f"https://www.basketball-reference.com/leagues/NBA_{year}_advanced.html"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:115.0) Gecko/20100101 Firefox/115.0"
    }

    response = requests.get(base_url, headers=headers)
    if response.status_code == 200:
        print(f"Successfully fetched advanced stats for year {year}")
    else:
        print(f"Failed to retrieve advanced stats for year {year}. Status code: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", {"class": "stats_table"})

    if not table:
        print(f"No advanced stats table found for year {year}.")
        return

    headers = [header.text.strip() for header in table.find("thead").find_all("th")]
    all_data = []
    rows = table.find("tbody").find_all("tr")
    for row in rows:
        cols = [col.text.strip() for col in row.find_all("td")]
        if cols:
            all_data.append(cols)

    stats_df = pd.DataFrame(all_data, columns=headers[1:])
    filename = os.path.join("data/raw", f'nba_player_advanced_stats_{year-1}-{year}.csv')
    stats_df.to_csv(filename, index=False)
    print(f"Advanced stats for {year-1}-{year} saved to {filename}")

def scrape_all_data(start_year, stop_year):
    for year in range(start_year, stop_year):
        print(f"Scraping data for {year-1}-{year} season...")
        scrape_nba_salaries(year, max_page=15)
        scrape_nba_per_game_stats(year)
        scrape_nba_advanced_stats(year)



scrape_all_data(2022, 2025)
