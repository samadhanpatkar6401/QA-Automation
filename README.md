# WorkflowPro QA Automation Framework 

This repository contains an end-to-end QA Automation framework built to validate the WorkflowPro  application using UI, API, and Integration testing.  
It follows industry-standard testing practices and is designed to demonstrate real-world QA automation skills suitable for internship and entry-level roles.

---

## Project Objectives

- Design a structured test plan
- Automate UI workflows using Playwright
- Validate REST APIs using Requests
- Perform end-to-end integration testing
- Generate automated HTML test reports
- Follow clean automation framework architecture

---

##  Tech Stack

- Programming Language: Python  
- UI Automation: Playwright  
- API Automation: Requests  
- Test Framework: Pytest  
- Reporting: pytest-html  
- Retry Logic: pytest-rerunfailures  

---

##  Test Coverage

### UI Testing
- Login functionality validation
- Project creation through UI
- UI element visibility and navigation checks

📁 Location: `tests/ui/`

---

### API Testing
- Project creation API validation
- Fetch and verify project details
- Response status and payload verification

📁 Location: `tests/api/`

---

### Integration Testing
- Complete flow: Login → Project Creation → Verification
- Ensures seamless interaction between UI and API layers

📁 Location: `tests/integration/`

---

##  Test Plan

A detailed test plan covering scope, strategy, test types, risks, and exit criteria is :
---

##  Test Data Management

Test data is separated from test logic to improve maintainability and reusability.

📁 Location: test_data/users.json

---

##  Setup Instructions

# 1 Clone the Repository

https://github.com/samadhanpatkar6401/QA-Automation
cd QA-Automation

# 2️ Create and Activate Virtual Environment
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

#3️ Install Dependencies
pip install -r requirements.txt

#4️ Install Playwright Browsers
playwright install

### Running Tests
Run All Tests
pytest

Run UI Tests Only
pytest tests/ui

Run API Tests Only
pytest tests/api

Run Integration Tests Only
pytest tests/integration

## Test Reports

HTML test reports are automatically generated after execution

Reports include test status, logs, and failure details

📁 Location:

reports/test_report.html

##Configured in pytest.ini

## Retry Failed Tests

Automatically retries failed tests to handle flaky scenarios

Implemented using pytest-rerunfailures



