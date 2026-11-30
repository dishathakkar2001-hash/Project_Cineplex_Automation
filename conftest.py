# Test Configuration and Shared Fixtures
# Tested on Cineplex website: https://www.cineplex.com/

import os
import re

import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Website URL and standard explicit wait time in seconds
BASE_URL = "https://www.cineplex.com/"
WAIT_SECONDS = 15


@pytest.fixture
def driver():
    """
    Setup and Teardown fixture for Chrome browser.
    Opens Chrome maximized before each test, and closes it when the test is done.
    """
    opts = Options()
    opts.add_argument("--start-maximized")
    drv = webdriver.Chrome(options=opts)
    yield drv
    drv.quit()


@pytest.fixture
def wait(driver):
    """
    Explicit wait fixture (15 seconds). Used across all tests instead of time.sleep().
    """
    return WebDriverWait(driver, WAIT_SECONDS)


@pytest.fixture
def home(driver):
    """
    Opens the Cineplex home page.
    Also handles the OneTrust cookie popup if it shows up so it doesn't block our clicks.
    """
    driver.get(BASE_URL)
    try:
        # Check if the "OK" / Accept cookie button is there, click it if found
        cookie_btn = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
        )
        cookie_btn.click()
    except TimeoutException:
        pass

    # Ensure any backdrop overlay is completely gone before tests start interacting
    try:
        WebDriverWait(driver, 6).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".onetrust-pc-dark-filter"))
        )
    except TimeoutException:
        pass
    return driver


# AI-assisted: Asked AI for help writing this pytest hook to capture a screenshot automatically whenever a test fails
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Takes a screenshot automatically and saves it in the screenshots folder if a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            os.makedirs("screenshots", exist_ok=True)
            # Remove special characters from test name so file name is valid
            clean_name = re.sub(r"[^A-Za-z0-9_-]", "_", item.name)
            drv.save_screenshot(f"screenshots/{clean_name}.png")


# AI-assisted: Asked AI how to add a clean summary report at the end of the pytest run to meet rubric requirements
def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """Prints a summary in the console at the end of execution."""
    passed = len(terminalreporter.stats.get("passed", []))
    failed = len(terminalreporter.stats.get("failed", []))
    skipped = len(terminalreporter.stats.get("skipped", []))
    total = passed + failed + skipped

    terminalreporter.write_line(f"\nTotal Tests Executed : {total}")
    terminalreporter.write_line(f"Passed               : {passed}")
    terminalreporter.write_line(f"Failed               : {failed}")
    terminalreporter.write_line(f"Skipped              : {skipped}\n")
