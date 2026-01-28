import requests
from utils.config import get_api_base_url

class APIClient:
    def __init__(self, token: str, tenant_id: str):
        self.base_url = get_api_base_url()
        self.headers = {
            "Authorization": f"Bearer {token}",
            "X-Tenant-ID": tenant_id,
            "Content-Type": "application/json"
        }

    def create_project(self, name: str, description: str, team_members: list):
        """
        Create a project using backend API
        """
        payload = {
            "name": name,
            "description": description,
            "team_members": team_members
        }

        response = requests.post(
            f"{self.base_url}/projects",
            json=payload,
            headers=self.headers,
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    def get_projects(self):
        """
        Fetch all projects for the tenant
        """
        response = requests.get(
            f"{self.base_url}/projects",
            headers=self.headers,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
