from dataclasses import dataclass
from typing import Dict, List, Optional, Union

@dataclass
class EntityConfig:
    primary_key: Union[str, List[str]]
    incremental_key: Optional[str] = None
    load_mode: str = "full"
    exclude: Optional[List[str]] = None

@dataclass
class SourceConfig:
    name: str
    kind: str
    settings: dict
    entities: Dict[str, EntityConfig]
