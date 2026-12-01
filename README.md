# Project_Cineplex_Automation

Automated testing project for the Cineplex website.

## Test Flows

Flow 1 – Movie Search (test_movie_search.py): Searches for movies listed in movies.csv, opens the first matching movie result, checks that the movie title matches on the details page, and saves a screenshot.

Flow 2 – Meetings Inquiry Form Negative Test (test_meetings_inquiry_negative.py): Navigates to the Meetings inquiry form, submits the form without filling in the required fields, verifies that the required-field error message appears, and saves a screenshot.

## How to Run the Tests

   - **Run all flows:**    
     pytest -v
     
   - **Run Flow 1 only:**     
     pytest test_movie_search.py -v
    
   - **Run Flow 2 only:**
     pytest test_meetings_inquiry_negative.py -v