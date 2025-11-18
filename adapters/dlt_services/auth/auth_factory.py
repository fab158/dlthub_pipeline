from core.interfaces.auth_interface import AuthInterface
from adapters.dlt.auth_strategies import BearerAuth, ApiKeyAuth, OAuthAuth
from typing import Dict

class AuthFactory:
    @staticmethod
    def create_auth_strategy(auth_config: Dict[str, str]) -> AuthInterface:
        auth_type = auth_config.get("type", "bearer").lower()
        if auth_type == "bearer":
            return BearerAuth(token_field=auth_config.get("token_field", "token"))
        elif auth_type == "api_key":
            return ApiKeyAuth(
                key_field=auth_config.get("key_field", "api_key"),
                header_name=auth_config.get("header_name", "X-API-KEY"),
            )
        elif auth_type == "oauth":
            return OAuthAuth(token_field=auth_config.get("token_field", "access_token"))
        else:
            raise ValueError(f"Unsupported auth type: {auth_type}")
