import argparse
from adapters.config.yaml_loader import YamlConfigLoader
from adapters.secret.gcp_secret_manager import GCPSecretManager
from core.services.pipeline_builder import PipelineBuilder
from adapters.dlt.pipeline_factory import PipelineFactory
from core.entities.source_config import SourceConfig
from core.interfaces.secret_manager import SecretManagerInterface
from core.interfaces.pipeline_service import PipelineServiceInterface

parser = argparse.ArgumentParser()
parser.add_argument("--config", required=True, help="Path to YAML config")
parser.add_argument("--gcp-project", required=True, help="GCP project ID for secrets")
args = parser.parse_args()

# Charger la config YAML
loader: YamlConfigLoader = YamlConfigLoader()
config: SourceConfig = loader.load_config(args.config)

# Secret Manager GCP
secret_manager: SecretManagerInterface = GCPSecretManager(project_id=args.gcp_project)

# Créer le pipeline
pipeline_service: PipelineServiceInterface = PipelineFactory.create_pipeline(config)

# Builder et exécution
builder: PipelineBuilder = PipelineBuilder(config, secret_manager, pipeline_service)
result: object = builder.build_and_run()

print(result)
