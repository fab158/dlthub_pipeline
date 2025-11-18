# adapters/dlt/auth_strategies.py
from core.interfaces.auth_interface import AuthInterface
from typing import Dict

class BearerAuth(AuthInterface):
    def __init__(self, token_field: str = "token"):
        self.token_field = token_field

    def get_headers(self, secrets: Dict[str, str]) -> Dict[str, str]:
        token = secrets.get(self.token_field)
        if not token:
            raise ValueError(f"Token field '{self.token_field}' not found in secrets")
        return {"Authorization": f"Bearer {token}"}

class ApiKeyAuth(AuthInterface):
    def __init__(self, key_field: str = "api_key", header_name: str = "X-API-KEY"):
        self.key_field = key_field
        self.header_name = header_name

    def get_headers(self, secrets: Dict[str, str]) -> Dict[str, str]:
        api_key = secrets.get(self.key_field)
        if not api_key:
            raise ValueError(f"API key field '{self.key_field}' not found in secrets")
        return {self.header_name: api_key}

class OAuthAuth(AuthInterface):
    def __init__(self, token_field: str = "access_token"):
        self.token_field = token_field

    def get_headers(self, secrets: Dict[str, str]) -> Dict[str, str]:
        token = secrets.get(self.token_field)
        if not token:
            raise ValueError(f"OAuth token field '{self.token_field}' not found in secrets")
        return {"Authorization": f"Bearer {token}"}
