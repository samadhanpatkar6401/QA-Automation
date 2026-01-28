from utils.ui_helpers import login
from playwright.sync_api import sync_playwright

def test_dashboard_projects_display():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        login(page, "admin@company1.com", "password123")
        page.wait_for_selector(".project-card")
        assert page.locator(".project-card").count() > 0
        browser.close()
