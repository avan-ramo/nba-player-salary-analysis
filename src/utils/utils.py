import math
import os
from difflib import get_close_matches
import re


def round_up(number: float) -> int:
    '''
    This function is going to take a float and return an integer
    by rounding up to the nearest int using the `math` library

    Args:
        number (float): original floating point number to round up

    Returns:
        number (int): original number rounded up to the nearest integer
    '''
    return math.ceil(number)



def verify_directory(path):
    """
    Verifies that the directory exists. Creates it if it doesn't.
    """
    if not os.path.exists(path):
        os.makedirs(path)



def fuzzy_match(player_name, potential_matches, cutoff=0.8):
    """
    Perform a fuzzy match for a player name against a list of potential matches.
    
    Args:
        player_name: The player name to match.
        potential_matches: List of potential matches.
        cutoff: Match quality threshold (default is 0.8).

    Returns: 
        The best match if found, otherwise None.
    """
    close_match = get_close_matches(player_name, potential_matches, n=1, cutoff=cutoff)
    return close_match[0] if close_match else None



def clean_player_name(player_name):
    """
    Clean player names by removing unwanted characters or patterns using regex.
    """
    cleaned_name = re.sub(r'\s+', ' ', player_name).strip()
    return cleaned_name



def get_team_mapping():
    """
    Return a dictionary that maps full team names to their abbreviations.
    """
    return {
        'Golden State Warriors': 'GSW',
        'Philadelphia 76ers': 'PHI',
        'Houston Rockets': 'HOU',
        'Los Angeles Lakers': 'LAL',
        'Brooklyn Nets': 'BRK',
        'Milwaukee Bucks': 'MIL',
        'Portland Trail Blazers': 'POR',
        'LA Clippers': 'LAC',
        'Miami Heat': 'MIA',
        'Utah Jazz': 'UTA',
        'Washington Wizards': 'WAS',
        'Toronto Raptors': 'TOR',
        'Phoenix Suns': 'PHO',
        'Minnesota Timberwolves': 'MIN',
        'Denver Nuggets': 'DEN',
        'Cleveland Cavaliers': 'CLE',
        'New Orleans Pelicans': 'NOP',
        'Charlotte Hornets': 'CHO',
        'Sacramento Kings': 'SAC',
        'Boston Celtics': 'BOS',
        'Chicago Bulls': 'CHI',
        'Atlanta Hawks': 'ATL',
        'Indiana Pacers': 'IND',
        'New York Knicks': 'NYK',
        'Dallas Mavericks': 'DAL',
        'Orlando Magic': 'ORL',
        'Detroit Pistons': 'DET',
        'Memphis Grizzlies': 'MEM',
        'San Antonio Spurs': 'SAS',
        'Oklahoma City Thunder': 'OKC'
    }



def get_stats_columns():
    """
    Returns a list of statistical columns of interest.
    """
    return [
        'Age', 'G', 'GS', 'MP', 'FG', 'FGA', 'FG%', '3P', '3PA', '3P%', '2P', '2PA', '2P%', 
        'eFG%', 'FT', 'FTA', 'FT%', 'ORB', 'DRB', 'TRB', 'AST', 'STL', 'BLK', 'TOV', 'PF', 
        'PTS', 'PER', 'TS%', '3PAr', 'FTr', 'ORB%', 'DRB%', 'TRB%', 'AST%', 'STL%', 'BLK%', 
        'TOV%', 'USG%', 'OWS', 'DWS', 'WS', 'WS/48', 'OBPM', 'DBPM', 'BPM', 'VORP'
    ]