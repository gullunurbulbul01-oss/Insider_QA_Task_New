Insider QA Automation Project

End-to-End Functional Testing with Selenium & Pytest
This project was developed to validate an end-to-end functional workflow on Insider’s career website. The automation framework is built using Selenium WebDriver, Pytest, and the Page Object Model (POM) architecture. The codebase is structured to maximize maintainability, reusability, and readability.

Purpose & Scope

The test scenario verifies the complete journey of a candidate navigating through QA job listings and accessing a job detail page.
The automation covers the following steps:
Launching the Insider homepage and accepting cookies
Navigating to the “Careers” page
Opening the Quality Assurance team through “See all teams”
Accessing open QA positions via “See all QA Jobs”
Applying the location filter: “Istanbul, Turkiye”
Applying the department filter: “Quality Assurance”
Validating that all listed positions match the selected department and location
Clicking the first “View Role” button
Verifying that the “Apply for this job” button is visible on the job details page
This scenario ensures that the critical recruitment workflow functions as expected from start to finish.

Technologies Used

Python 3.x
Selenium WebDriver
Pytest
Page Object Model (POM)
ChromeDriver
WebDriverWait & Expected Conditions

Project Structure
project/
│
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── careers_page.py
│   ├── QA_page.py
│
├── test/
│   ├── test_page.py
│
├── requirements.txt
└── README.md


The pages/ directory contains separate classes for each page, following the POM structure.
The test/ directory includes the main pytest script that executes the end-to-end scenario.

Technical Notes

WebDriverWait is used to handle dynamic page content.
JavaScript click is implemented when necessary due to animated elements.
Scrolling is controlled and limited—performed only until the required heading becomes visible.
All interactions are handled through reusable methods defined in BasePage.
The structure follows industry-standard QA automation principles for clean, maintainable test design.

Conclusion

This project delivers a stable, well-structured, and maintainable automation scenario for validating the QA job application workflow on Insider’s career website.
With its POM-based architecture, clean code practices, and controlled synchronization mechanisms, the test ensures consistent and reliable execution.
