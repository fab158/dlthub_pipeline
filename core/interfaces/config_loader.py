from abc import ABC, abstractmethod
from core.entities.source_config import SourceConfig

class ConfigLoaderInterface(ABC):
    @abstractmethod
    def load_config(self, path: str) -> SourceConfig:
        pass
