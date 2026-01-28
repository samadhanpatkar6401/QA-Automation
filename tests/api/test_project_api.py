import requests
import pytest
from utils.api_client import create_project

def test_create_project_api():
    token = "FAKE_TOKEN"
    tenant_id = "company1"
    project = create_project(token, tenant_id, "API Test Project")
    assert project["name"] == "API Test Project"
    assert project["status"] == "active"
