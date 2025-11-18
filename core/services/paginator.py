from typing import Dict, Any, Optional, Iterator
import requests

class Paginator:
    def __init__(
        self,
        endpoint: str,
        headers: Dict[str, str],
        page_param: str = "page",
        page_size_param: str = "limit",
        page_size: int = 100,
        data_field: str = "data",
        next_cursor_field: str = "next_cursor",
    ):
        self.endpoint = endpoint
        self.headers = headers
        self.page_param = page_param
        self.page_size_param = page_size_param
        self.page_size = page_size
        self.data_field = data_field
        self.next_cursor_field = next_cursor_field

    def paginate(self) -> Iterator[Any]:
        next_cursor = None
        while True:
            params = {}
            if next_cursor and self.page_param:
                params[self.page_param] = next_cursor
            params[self.page_size_param] = self.page_size
            response = requests.get(self.endpoint, headers=self.headers, params=params)
            response.raise_for_status()
            data = response.json()
            yield data[self.data_field]
            next_cursor = data.get(self.next_cursor_field)
            if not next_cursor:
                break
