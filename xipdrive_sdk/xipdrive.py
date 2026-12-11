"""XipDrive, the client each of the SDK's calls takes."""

from typing import Any

from .api_version import API_VERSION
from .client import AuthenticatedClient

BASE_URL = "https://api.xipdrive.com"


class XipDrive(AuthenticatedClient):
    """XipDrive's API, as each call in ``xipdrive_sdk.api`` takes it: ``XipDrive(api_key)``. Every
    request carries the key as a bearer token, and ``API_VERSION`` in its ``Xip-Version`` header.
    ``raise_on_unexpected_status`` is True unless it is named: a status the document doesn't give
    raises ``errors.UnexpectedStatus``. ``options`` are the generated ``AuthenticatedClient``'s, such
    as ``timeout``, ``headers`` or ``httpx_args``."""

    __slots__ = ()

    def __init__(self, api_key: str = "", *, base_url: str = BASE_URL, **options: Any) -> None:
        # with_headers, with_cookies and with_timeout copy a client by attrs.evolve, which gives
        # each of the generated client's fields by its own name: the key comes as token.
        key = options.pop("token", api_key)
        options.setdefault("raise_on_unexpected_status", True)
        headers = {**options.pop("headers", {}), "Xip-Version": API_VERSION}
        super().__init__(base_url=base_url, token=key, headers=headers, **options)

    def __repr__(self) -> str:
        # The generated client's own would show the key, and the Authorization header it keeps.
        return f"XipDrive(base_url={self._base_url!r})"
