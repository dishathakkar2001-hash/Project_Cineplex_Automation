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
        
        driver.execute_script("arguments[0].click();", menu_btn)
        parties_link = wait.until(EC.element_to_be_clickable(PARTIES_AND_GROUPS_LINK))
    driver.execute_script("arguments[0].click();", parties_link)

    # Step 4: Click on 'Meetings'
    wait.until(EC.url_contains("/parties-and-groups"))
    meetings_link = wait.until(EC.presence_of_element_located(MEETINGS_CARD))
    
    # AI-assisted: Scrolled element into view and used javascript click to avoid overlay interception
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", meetings_link)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", meetings_link)

    # Step 5: Click on the 'Inquire now' button
    wait.until(EC.url_contains("/parties-and-groups/meetings"))
    inquire_btn = wait.until(EC.presence_of_element_located(INQUIRE_NOW_BUTTON))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", inquire_btn)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", inquire_btn)

    # Assertion 1: Verify we landed on the inquiry form page
    wait.until(EC.url_contains("/parties-and-groups/inquiry-form"))
    assert "/parties-and-groups/inquiry-form" in driver.current_url, (
        f"Expected inquiry form URL, but was: {driver.current_url}"
    )

    # Step 6: Scroll down to the bottom of the form and click 'Submit' with empty fields
    submit_btn = wait.until(EC.presence_of_element_located(SUBMIT_BUTTON))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
    time.sleep(1)

    # Assertion 2: Verify the Submit button is visible on the screen
    assert submit_btn.is_displayed(), "Submit button was not visible on the inquiry form"

    driver.execute_script("arguments[0].click();", submit_btn)  

    # Step 7: Page scrolls up automatically on validation; scroll back down to the submit button
    time.sleep(1)
    error_elem = wait.until(EC.presence_of_element_located(ERROR_MESSAGE))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", error_elem)
    time.sleep(1)

    # Step 8: Validate the error: "Sorry, please fill in the required field(s)."
    actual_text = error_elem.text.strip()
    
    # Assertion 4: Verify the error message text matches the expected required field warning
    assert EXPECTED_ERROR in actual_text, (
        f"Expected error '{EXPECTED_ERROR}', but found '{actual_text}'"
    )

    # Step 9: Capture a screenshot for test execution evidence
    os.makedirs("screenshots", exist_ok=True)
    screenshot_file = "screenshots/meetings_inquiry_negative_error.png"
    driver.save_screenshot(screenshot_file)