import json
from playwright.sync_api import Page
from utils.waits import wait_for_dashboard

def ui_login(page: Page, email: str, password: str):
    """
    UI login helper with proper waits.
    2FA is assumed disabled or bypassed for automation users.
    """
    page.goto("/login")
    page.fill("#email", email)
    page.fill("#password", password)
    page.click("#login-btn")

    # Explicit wait to avoid flaky dashboard load
    wait_for_dashboard(page)


def get_api_token(user_role: str) -> str:
    """
    Mocked token provider.
    In real systems this may call an auth API or use secrets manager.
    """
    # Assumption: tokens are pre-generated for test users
    tokens = {
        "admin": "ADMIN_FAKE_TOKEN",
        "manager": "MANAGER_FAKE_TOKEN",
        "employee": "EMPLOYEE_FAKE_TOKEN"
    }

    return tokens.get(user_role)
