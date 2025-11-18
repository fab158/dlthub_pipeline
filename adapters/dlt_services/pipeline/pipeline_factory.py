from core.entities.source_config import SourceConfig
from core.interfaces.pipeline_service import PipelineServiceInterface
from adapters.dlt.sql_pipeline import SqlDbPipelineService
from adapters.dlt.api_pipeline import ApiPipelineService
from adapters.dlt.bearer_auth import BearerAuth

class DltPipelineFactory:
    @staticmethod
    def create_pipeline(config: SourceConfig) -> PipelineServiceInterface:
        kind = config.kind.upper()
        if kind == "SQL_DB":
            # Retourne explicitement l'interface
            pipeline: PipelineServiceInterface = SqlDbPipelineService()
            return pipeline
        elif kind == "API_REST":
            auth_conf = config.settings.get("auth", {})
            auth_type = auth_conf.get("type", "bearer")
            if auth_type == "bearer":
                auth = BearerAuth(token_field=auth_conf.get("token_field", "token"))
            else:
                raise NotImplementedError(f"Auth type {auth_type} not implemented")
            pipeline: PipelineServiceInterface = ApiPipelineService(auth=auth)
            return pipeline
        else:
            raise ValueError(f"Unknown source kind: {kind}")
