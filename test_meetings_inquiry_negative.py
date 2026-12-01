# Flow 2: Negative Test - Meetings Inquiry Form with Empty Required Fields
# Tests navigating from Home -> Menu -> Parties & Groups -> Meetings -> Inquire now ->
# Scroll down and click Submit without filling required fields ->
# Page auto-scrolls up, so we scroll back down to the Submit button ->
# Validate the error message below submit button: "Sorry, please fill in the required field(s)." ->
# Take a screenshot as project execution evidence.

import os
import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

# Web elements locators found using Chrome DevTools:
MENU_BUTTON = (By.ID, "hamburger-button")
PARTIES_AND_GROUPS_LINK = (By.XPATH, "//a[contains(., 'Parties & Groups') or @id='parties-&-groups']")
MEETINGS_CARD = (By.XPATH, "//a[contains(@href, '/parties-and-groups/meetings')] | //h3[text()='Meetings']/ancestor::a")
INQUIRE_NOW_BUTTON = (By.XPATH, "//button[contains(., 'Inquire now')]")
SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' and contains(., 'Submit')]")
ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Sorry, please fill in the required field(s).')]")

EXPECTED_ERROR = "Sorry, please fill in the required field(s)."

def test_meetings_inquiry_empty_submit_shows_required_error(driver, wait, home):
    
    # Step 1: Open Cineplex home page (handled by 'home' fixture)
    # Step 2: Click 'Menu' in the navigation header
    menu_btn = wait.until(EC.element_to_be_clickable(MENU_BUTTON))
    driver.execute_script("arguments[0].click();", menu_btn)

    # Step 3: Select 'Parties & Groups' from the menu drawer
    try:
        parties_link = wait.until(EC.element_to_be_clickable(PARTIES_AND_GROUPS_LINK))
    except Exception:
        # Fallback in case menu drawer animation needed a second trigger
        driver.execute_script("arguments[0].click();", menu_btn)
        parties_link = wait.until(EC.element_to_be_clickable(PARTIES_AND_GROUPS_LINK))
    driver.execute_script("arguments[0].click();", parties_link)