from core.interfaces.secret_manager import SecretManagerInterface
from core.interfaces.pipeline_service import PipelineServiceInterface
from core.entities.source_config import SourceConfig

class PipelineBuilder:
    def __init__(self, config: SourceConfig,
                 secret_manager: SecretManagerInterface,
                 pipeline_service: PipelineServiceInterface):
        self.config = config
        self.secret_manager = secret_manager
        self.pipeline_service = pipeline_service

    def build_and_run(self):
        self.pipeline_service.build_pipeline(self.config, self.secret_manager)
        return self.pipeline_service.run_pipeline()
