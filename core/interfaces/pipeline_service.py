from abc import ABC, abstractmethod
from core.entities.source_config import SourceConfig
from core.interfaces.secret_manager import SecretManagerInterface
from typing import Protocol

class PipelineServiceInterface(ABC):
    @abstractmethod
    def build_pipeline(self, config: SourceConfig, secret_manager: SecretManagerInterface) -> None:
        """Construire le pipeline depuis la configuration et le secret manager"""
        pass

    @abstractmethod
    def run_pipeline(self) -> None:
        """Exécuter le pipeline et retourner le résultat"""
        pass
