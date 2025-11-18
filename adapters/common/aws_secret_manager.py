import boto3, json
from core.interfaces.secret_manager import SecretManagerInterface
from typing import Dict

class AWSSecretManager(SecretManagerInterface):
    def __init__(self, region_name: str):
        self.client = boto3.client("secretsmanager", region_name=region_name)

    def get_secret(self, secret_name: str) -> Dict[str, str]:
        resp = self.client.get_secret_value(SecretId=secret_name)
        return json.loads(resp["SecretString"])
