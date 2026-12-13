"""The answers the stand-in gives, which are the document's own: the example it gives each success
answer of an operation, and the refusal its error responses show."""

import json

from tests.contract import Operation, load
from tests.standin import Reply

# The id of a folder, a file, an upload or any other thing the specs name, a ULID as the document
# takes one.
ID = "01JCB6S8E9F0G1H2J3K4M5N6P7"

# The id of the request a refusal answers, which the API makes up.
REQUEST_ID = "01JCB7A1B2C3D4E5F6G7H8J9K0"

# A signed address of a file's content, which getFileContent redirects to.
SIGNED_ADDRESS = "https://content.example.com/signed/0001"


def operation(operation_id: str) -> Operation:
    """The document's operation of the id."""
    return next(found for found in load().operations if found.id == operation_id)


def success(operation: Operation) -> Reply:
    """The reply the document's example gives an operation's first success answer."""
    media_type, body = load().example(operation, operation.success)
    headers = {"Location": SIGNED_ADDRESS} if operation.id == "getFileContent" else {}
    return Reply(operation.success, body, media_type or "application/json", headers)


def refusal(status: int, code: str) -> Reply:
    """A refusal the API gives, as the document shows its errors: a code, no details, the id of the
    request and the address that explains it."""
    body = {
        "error": {
            "code": code,
            "details": [],
            "request_id": REQUEST_ID,
            "doc_url": "https://developer.xipdrive.com/docs/api/#error-" + code,
        }
    }
    return Reply(status, json.dumps(body))
