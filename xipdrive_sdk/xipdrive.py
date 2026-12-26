"""XipDrive, the client each of the SDK's calls takes."""

import re
from typing import Any

from .api_version import API_VERSION
from .client import AuthenticatedClient

BASE_URL = "https://api.xipdrive.com"

# What a key is, whole: printable ASCII with no space.
_KEY = re.compile(r"[!-~]+")
# What comes before it in its header, as Bearer does: printable ASCII that starts with no space.
_PREFIX = re.compile(r"[!-~][ -~]*")


class XipDrive(AuthenticatedClient):
    """The client each call in ``xipdrive_sdk.api`` takes: ``XipDrive(api_key)``.

    The key goes without the spaces and line breaks around it, which one pasted or read from a file
    may have. One that holds a space, a line break or a non-ASCII character still raises
    ``ValueError``, which quotes none of it.
    """

    __slots__ = ()

    def __init__(self, api_key: str = "", *, base_url: str = BASE_URL, **options: Any) -> None:
        # with_headers, with_cookies and with_timeout copy a client by attrs.evolve, which gives
        # each of the generated client's fields by its own name: the key comes as token.
        token = options.pop("token", api_key)
        if token:
            token = token.strip()
        # The error of a header that can't be sent quotes it, and your own logs would keep it, so
        # the key's is refused here first, unquoted. An empty key is the API's to refuse.
        if token and not _KEY.fullmatch(token):
            raise ValueError(
                "xipdrive: the API key holds a space, a line break or a non-ASCII character"
            )
        prefix = options.get("prefix")
        if token and prefix and not _PREFIX.fullmatch(prefix):
            raise ValueError(
                "xipdrive: the key's prefix starts with a space, or holds a line break or a "
                "non-ASCII character"
            )
        # A status the document doesn't give raises errors.UnexpectedStatus unless a client says not.
        options.setdefault("raise_on_unexpected_status", True)
        # Every request names the version of the API the SDK is generated from.
        headers = {**options.pop("headers", {}), "Xip-Version": API_VERSION}
        super().__init__(base_url=base_url, token=token, headers=headers, **options)

    def __repr__(self) -> str:
        # The generated client's own would show the key, and the Authorization header it keeps.
        return f"XipDrive(base_url={self._base_url!r})"
