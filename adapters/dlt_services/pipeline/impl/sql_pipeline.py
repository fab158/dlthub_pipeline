import dlt
from core.interfaces.pipeline_service import PipelineServiceInterface
from core.entities.source_config import SourceConfig
from core.interfaces.secret_manager import SecretManagerInterface

class DltSqlDbPipelineService(PipelineServiceInterface):
    def build_pipeline(self, config: SourceConfig, secret_manager: SecretManagerInterface) -> None:
        secrets = secret_manager.get_secret(config.settings["secret_name"])
        db_type = config.settings.get("db_type")
        host = secrets["host"]
        port = secrets["port"]
        user = secrets["user"]
        password = secrets["password"]
        dbname = secrets["dbname"]

        conn_uri = f"{db_type}://{user}:{password}@{host}:{port}/{dbname}"

        @dlt.source(name=config.name)
        def source():
            for ename, econf in config.entities.items():
                yield dlt.resource(
                    name=ename,
                    primary_key=econf.primary_key,
                    write_disposition=econf.load_mode
                )(lambda: f"SELECT * FROM {ename}")

        self.source = source
        self.pipeline = dlt.pipeline(
            pipeline_name=config.name,
            destination=config.settings["destination"],
            dataset_name=config.settings["dataset_name"]
        )

    def run_pipeline(self):
        return self.pipeline.run(self.source())
