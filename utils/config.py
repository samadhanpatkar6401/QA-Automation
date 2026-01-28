import os

def get_env():
    return os.getenv("ENV", "prod")

def get_base_url():
    env = get_env()
    urls = {
        "dev": "https://dev.workflowpro.com",
        "staging": "https://staging.workflowpro.com",
        "prod": "https://app.workflowpro.com"
    }
    return urls[env]

def get_api_base_url():
    return f"{get_base_url()}/api/v1"

def get_browser():
    return os.getenv("BROWSER", "chromium")

def get_tenant_domain(tenant: str):
    """
    Example: company1.workflowpro.com
    """
    return f"https://{tenant}.workflowpro.com"
