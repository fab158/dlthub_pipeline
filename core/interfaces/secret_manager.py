
from abc import ABC, abstractmethod

class SecretManagerInterface(ABC):
    @abstractmethod
    def get_secret(self, secret_name: str) -> dict:
        pass
