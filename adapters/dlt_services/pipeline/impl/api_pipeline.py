import dlt
from core.interfaces.pipeline_service import PipelineServiceInterface
from core.entities.source_config import SourceConfig
from core.interfaces.secret_manager import SecretManagerInterface
from core.services.paginator import Paginator
from adapters.dlt.auth_factory import AuthFactory
from typing import Dict

class DltApiPipelineService(PipelineServiceInterface):
    def __init__(self, auth_config: Dict[str, str]):
        self.auth = AuthFactory.create_auth_strategy(auth_config)

    def build_pipeline(self, config: SourceConfig, secret_manager: SecretManagerInterface) -> None:
        secrets = secret_manager.get_secret(config.settings["secret_name"])
        headers = self.auth.get_headers(secrets)
        endpoint = config.settings["endpoint"]
        pagination_conf = config.settings.get("pagination", {})

        @dlt.source(name=config.name)
        def source():
            for ename, econf in config.entities.items():
                url = f"{endpoint}/{ename}"
                paginator = Paginator(
                    endpoint=url,
                    headers=headers,
                    page_param=pagination_conf.get("page_param", "page"),
                    page_size_param=pagination_conf.get("page_size_param", "limit"),
                    page_size=pagination_conf.get("page_size", 100),
                    data_field=pagination_conf.get("data_field", "data"),
                    next_cursor_field=pagination_conf.get("next_cursor_field", "next_cursor"),
                )
                for page_data in paginator.paginate():
                    yield dlt.resource(
                        name=ename,
                        primary_key=econf.primary_key,
                        write_disposition=econf.load_mode,
                    )(lambda: page_data)

        self.source = source
        self.pipeline = dlt.pipeline(
            pipeline_name=config.name,
            destination=config.settings["destination"],
            dataset_name=config.settings["dataset_name"],
        )

    def run_pipeline(self):
        return self.pipeline.run(self.source())
