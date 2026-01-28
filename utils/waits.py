from playwright.sync_api import Page, TimeoutError

DEFAULT_TIMEOUT = 10000  # 10 seconds

def wait_for_dashboard(page: Page):
    """
    Wait until dashboard is fully loaded
    """
    try:
        page.wait_for_selector(
            ".welcome-message",
            timeout=DEFAULT_TIMEOUT
        )
    except TimeoutError:
        raise AssertionError("Dashboard did not load in expected time")

def wait_for_projects(page: Page):
    """
    Wait until project cards appear
    """
    page.wait_for_selector(
        ".project-card",
        timeout=DEFAULT_TIMEOUT
    )
