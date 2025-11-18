from abc import ABC, abstractmethod
from typing import Dict

class AuthInterface(ABC):
    @abstractmethod
    def get_headers(self, secrets: Dict[str, str]) -> Dict[str, str]:
        pass
