from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

import requests


@dataclass
class ApiClient:
    base_url: str

    def _headers(self, token: Optional[str]) -> Dict[str, str]:
        headers: Dict[str, str] = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        return headers

    def get(self, path: str, token: Optional[str] = None, params: Optional[dict] = None) -> Any:
        r = requests.get(f"{self.base_url}{path}", headers=self._headers(token), params=params, timeout=30)
        r.raise_for_status()
        return r.json()

    def post(self, path: str, token: Optional[str] = None, json: Optional[dict] = None) -> Any:
        r = requests.post(f"{self.base_url}{path}", headers=self._headers(token), json=json, timeout=30)
        r.raise_for_status()
        return r.json()

    def patch(self, path: str, token: Optional[str] = None, json: Optional[dict] = None) -> Any:
        r = requests.patch(f"{self.base_url}{path}", headers=self._headers(token), json=json, timeout=30)
        r.raise_for_status()
        return r.json()

    def delete(self, path: str, token: Optional[str] = None) -> Any:
        r = requests.delete(f"{self.base_url}{path}", headers=self._headers(token), timeout=30)
        r.raise_for_status()
        if r.content:
            return r.json()
        return None
