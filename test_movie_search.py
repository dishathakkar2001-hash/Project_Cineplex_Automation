# Flow 1: Data-Driven Movie Search Test
# Tests searching for movies loaded from movies.csv, clicking the 1st result, validating the movie name, and capturing a details page screenshot.

import csv
import os
import pathlib
import time

import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Path to the CSV file containing our test data (at least 3 rows)
DATA_FILE = pathlib.Path(__file__).parent / "movies.csv"

# Web elements locators found using Chrome DevTools:
SEARCH_BUTTON = (By.ID, "meta-nav-menu--searchv2")
SEARCH_INPUT = (By.CSS_SELECTOR, "input[data-testid='movie-search']")
MOVIE_LINKS = (By.CSS_SELECTOR, "a[href*='/movie/']")
PAGE_HEADING = (By.TAG_NAME, "h1")


# AI-assisted: Looked up how to use csv.DictReader to read movie titles from a CSV file into a list
def read_movie_names():
    """Reads movie titles from movies.csv for data-driven testing."""
    with open(DATA_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return [row["search_term"].strip() for row in reader if row.get("search_term")]
