import pytest
from utils.ui_helpers import login
from playwright.sync_api import sync_playwright, TimeoutError

@pytest.mark.flaky(reruns=2)
def test_user_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        login(page, "admin@company1.com", "password123")
        assert "dashboard" in page.url
        assert page.locator(".welcome-message").is_visible()
        browser.close()

def test_multi_tenant_access():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        login(page, "user@company2.com", "password123")
        page.wait_for_selector(".project-card")
        projects = page.locator(".project-card").all()
        for project in projects:
            assert "Company2" in project.text_content()
        browser.close()
