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
