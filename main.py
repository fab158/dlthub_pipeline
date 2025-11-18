import argparse
from adapters.config.yaml_loader import YamlConfigLoader
from adapters.secret.aws_secret_manager import AWSSecretManager
from core.services.pipeline_builder import PipelineBuilder
from adapters.dlt.pipeline_factory import PipelineFactory
from core.entities.source_config import SourceConfig
from core.interfaces.secret_manager import SecretManagerInterface
from core.interfaces.pipeline_service import PipelineServiceInterface

parser = argparse.ArgumentParser()
parser.add_argument("--config", required=True, help="Path to YAML config")
args = parser.parse_args()


loader: YamlConfigLoader = YamlConfigLoader()
config: SourceConfig = loader.load_config(args.config)


secret_manager: SecretManagerInterface = AWSSecretManager(
    region_name=config.settings.get("aws_region")
)

pipeline_service: PipelineServiceInterface = PipelineFactory.create_pipeline(config)

builder: PipelineBuilder = PipelineBuilder(config, secret_manager, pipeline_service)
result: object = builder.build_and_run()

print(result)
