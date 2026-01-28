import pytest
import requests
from utils.api_client import create_project
from utils.ui_helpers import login
from playwright.sync_api import sync_playwright

API_BASE = "https://app.workflowpro.com/api/v1"

@pytest.mark.integration
def test_project_creation_flow():
    token = "FAKE_TOKEN"
    tenant_id = "company1"

    # Step 1: Create project via API
    project = create_project(token, tenant_id, "Integration Test Project")
    project_name = project["name"]

    # Step 2: Verify in Web UI
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        login(page, "admin@company1.com", "password123")
        page.wait_for_selector(".project-card")
        assert any(project_name in card.text_content() for card in page.locator(".project-card").all())
        browser.close()

    # Step 3: Tenant Isolation
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        login(page, "user@company2.com", "password123")
        page.wait_for_selector(".project-card")
        assert all(project_name not in card.text_content() for card in page.locator(".project-card").all())
        browser.close()
