# adapters/secret/gcp_secret_manager.py
from core.interfaces.secret_manager import SecretManagerInterface
from google.cloud import secretmanager
from typing import Dict
import json

class GCPSecretManager(SecretManagerInterface):
    def __init__(self, project_id: str):
        self.client = secretmanager.SecretManagerServiceClient()
        self.project_id = project_id

    def get_secret(self, secret_name: str) -> Dict[str, str]:
        """
        Récupère le secret depuis GCP Secret Manager.
        secret_name : le nom du secret dans GCP
        """
        name = f"projects/{self.project_id}/secrets/{secret_name}/versions/latest"
        response = self.client.access_secret_version(request={"name": name})
        secret_string = response.payload.data.decode("UTF-8")
        return json.loads(secret_string)
