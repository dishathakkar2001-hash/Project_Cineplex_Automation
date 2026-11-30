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

# Path to the CSV file containing our test data
DATA_FILE = pathlib.Path(__file__).parent / "movies.csv"

# Web elements locators found using Chrome DevTools:
SEARCH_BUTTON = (By.ID, "meta-nav-menu--searchv2")
SEARCH_INPUT = (By.CSS_SELECTOR, "input[data-testid='movie-search']")
MOVIE_LINKS = (By.CSS_SELECTOR, "a[href*='/movie/']")
PAGE_HEADING = (By.TAG_NAME, "h1")


# AI-assisted: Read movie titles from a CSV file into a list
def read_movie_names():
    """Reads movie titles from movies.csv for data-driven testing."""
    with open(DATA_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return [row["search_term"].strip() for row in reader if row.get("search_term")]


# Run the test for each movie title found in movies.csv
@pytest.mark.parametrize("movie_title", read_movie_names())
def test_search_movie_by_title(driver, wait, home, movie_title):
    
    # Step 1: Open the search page by clicking the Search button
    search_icon = wait.until(EC.element_to_be_clickable(SEARCH_BUTTON))

    # AI-assisted: Repeatedly clicked until search input becomes visible to handle React lazy initialization
    search_box = None
    for _ in range(5):
        try:
            driver.execute_script("arguments[0].click();", search_icon)
            search_box = WebDriverWait(driver, 2).until(EC.visibility_of_element_located(SEARCH_INPUT))
            break
        except TimeoutException:
            try:
                search_icon.click()
                search_box = WebDriverWait(driver, 2).until(EC.visibility_of_element_located(SEARCH_INPUT))
                break
            except Exception:
                time.sleep(1)

    if search_box is None:
        search_box = wait.until(EC.visibility_of_element_located(SEARCH_INPUT))

    # Step 2: Type the movie title into the search box
    search_box.clear()
    search_box.send_keys(movie_title)

    # Step 3: Wait for Cineplex live search to show results
    # AI-assisted: Used AI to help write this custom condition to wait until search results matching our term appear
    def movie_results_appeared(drv):
        links = drv.find_elements(*MOVIE_LINKS)
        return [link for link in links if movie_title.lower() in link.text.lower() and link.is_displayed()]

    matching_links = wait.until(movie_results_appeared)

    # Assertion 1: Make sure search results are actually displayed on screen
    all_results = [r for r in driver.find_elements(*MOVIE_LINKS) if r.is_displayed()]
    assert len(all_results) > 0, f"No results were displayed for search: '{movie_title}'"

    # Assertion 2: Make sure at least one result contains our searched movie title
    assert len(matching_links) > 0, f"No result found matching '{movie_title}'"

    # Step 4: Click on the 1st movie result
    matching_links[0].click()

    # Step 5: Wait for movie details page to load
    wait.until(EC.url_contains("/movie/"))

    # Assertion 3: Verify the browser navigated to a movie details URL (contains '/movie/')
    assert "/movie/" in driver.current_url, f"Expected URL to contain '/movie/', but was {driver.current_url}"

    # Step 6: Scroll down slightly so the title, full movie details, and synopsis are all visible
    driver.execute_script("window.scrollBy(0, 250);")
    time.sleep(2)

    # Step 7: Validate the movie name on the details page
    heading_element = wait.until(EC.visibility_of_element_located(PAGE_HEADING))
    heading_text = heading_element.text.lower()

    # Assertion 4: Validate that the heading contains the searched movie title
    assert movie_title.lower() in heading_text, f"Expected '{movie_title}' in heading, but found '{heading_text}'"

    # Step 8: Take a screenshot of the movie details page for project execution evidence
    os.makedirs("screenshots", exist_ok=True)
    screenshot_file = f"screenshots/movie_details_{movie_title}.png"
    driver.save_screenshot(screenshot_file)

    # Print success message to terminal
    print(f"Successfully tested: '{movie_title}' - Screenshot saved to {screenshot_file}")