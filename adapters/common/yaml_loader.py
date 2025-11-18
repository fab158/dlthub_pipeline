import yaml
from core.entities.source_config import SourceConfig, EntityConfig
from core.interfaces.config_loader import ConfigLoaderInterface

class YamlConfigLoader(ConfigLoaderInterface):
    def load_config(self, path: str) -> SourceConfig:
        with open(path) as f:
            raw = yaml.safe_load(f)
        src = raw["sources"]
        entities = {}
        for ename, cfg in src["entities"].items():
            entities[ename] = EntityConfig(
                primary_key=cfg["primary_key"],
                incremental_key=cfg.get("incremental_key"),
                load_mode=cfg.get("load_mode", "full"),
                exclude=cfg.get("exclude")
            )
        return SourceConfig(
            name=src["name"],
            kind=src["kind"],
            settings=src["settings"],
            entities=entities
        )
