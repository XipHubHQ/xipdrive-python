"""XipDrive, the client each of the SDK's calls takes."""

from typing import Any

from .api_version import API_VERSION
from .client import AuthenticatedClient

BASE_URL = "https://api.xipdrive.com"


class XipDrive(AuthenticatedClient):
    """The client each call in ``xipdrive_sdk.api`` takes: ``XipDrive(api_key)``."""

    __slots__ = ()

    def __init__(self, api_key: str = "", *, base_url: str = BASE_URL, **options: Any) -> None:
        # with_headers, with_cookies and with_timeout copy a client by attrs.evolve, which gives
        # each of the generated client's fields by its own name: the key comes as token.
        key = options.pop("token", api_key)
        # A status the document doesn't give raises errors.UnexpectedStatus unless a client says not.
        options.setdefault("raise_on_unexpected_status", True)
        # Every request names the version of the API the SDK is generated from.
        headers = {**options.pop("headers", {}), "Xip-Version": API_VERSION}
        super().__init__(base_url=base_url, token=key, headers=headers, **options)

    def __repr__(self) -> str:
        # The generated client's own would show the key, and the Authorization header it keeps.
        return f"XipDrive(base_url={self._base_url!r})"
