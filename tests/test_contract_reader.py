"""The reader is held to failing too: each thing the document refuses in a request or an answer is
refused, by name, so that a spec reading the SDK's requests as fitting can fail."""

import json

import httpx

from tests import answers
from tests.answers import ID
from tests.contract import load

# The version the document is, which each request's Xip-Version names.
VERSION = load().version

FOLDER = f"https://api.xipdrive.com/folders/{ID}/items"
UPLOADS = "https://api.xipdrive.com/uploads"
ITEM = f"https://api.xipdrive.com/items/{ID}"
CONTENT = f"https://api.xipdrive.com/files/{ID}/content"


def request_of(
    method: str, address: str, headers: list[tuple[str, str]], body: str = ""
) -> httpx.Request:
    """A request of method to address, with the headers and the body given."""
    return httpx.Request(method, address, headers=headers, content=body.encode())


def signed(*more: tuple[str, str]) -> list[tuple[str, str]]:
    """The key and the version as the SDK sends them, then each header more gives."""
    key = ("Authorization", "Bearer xipdrive_key_live_example")
    return [key, ("Xip-Version", VERSION), *more]


def as_json(idempotency_key: str) -> list[tuple[str, str]]:
    """The headers of a request with a JSON body, signed and with its idempotency key."""
    return signed(("Content-Type", "application/json"), ("Idempotency-Key", idempotency_key))


def test_the_reader_takes_a_request_that_fits() -> None:
    request = request_of("GET", f"{FOLDER}?limit=20", signed())

    operation, refused = load().read_request(request, VERSION)

    assert operation == "listFolderItems"
    assert refused == []


def test_the_reader_refuses_no_key_two_versions_too_many_items_and_an_unknown_parameter() -> None:
    twice = [("Xip-Version", VERSION), ("Xip-Version", VERSION)]
    request = request_of("GET", f"{FOLDER}?limit=101&colour=red", twice)

    operation, refused = load().read_request(request, VERSION)

    assert operation == "listFolderItems"
    assert refused == [
        "Authorization is [], not one bearer key",
        f'Xip-Version is ["{VERSION}" "{VERSION}"], not {VERSION}',
        "query limit is 101, past its maximum of 100",
        "header Xip-Version is sent 2 times",
        "query colour is no parameter of listFolderItems",
    ]


def test_the_reader_refuses_a_member_it_doesnt_take_and_a_size_under_the_least() -> None:
    body = '{"size_bytes":-1,"colour":"red"}'
    request = request_of("POST", UPLOADS, as_json("create-upload-1"), body)

    operation, refused = load().read_request(request, VERSION)

    assert operation == "createUpload"
    assert refused == [
        "body.colour is no member it takes",
        "body.size_bytes is -1, past its minimum of 0",
    ]


def test_the_reader_refuses_a_request_without_the_idempotency_key_it_requires() -> None:
    body = '{"size_bytes":1}'
    request = request_of("POST", UPLOADS, signed(("Content-Type", "application/json")), body)

    operation, refused = load().read_request(request, VERSION)

    assert operation == "createUpload"
    assert refused == ["header Idempotency-Key is missing"]


def test_the_reader_reads_a_patterns_end_as_the_end_of_the_text() -> None:
    # Python's $ also matches before a last line break, where the document's pattern doesn't: a media
    # type that ends in one is refused.
    body = '{"size_bytes":1,"media_type":"image/png\\n"}'
    request = request_of("POST", UPLOADS, as_json("create-upload-1"), body)

    operation, refused = load().read_request(request, VERSION)

    assert operation == "createUpload"
    assert len(refused) == 1
    assert refused[0].startswith('body.media_type is "image/png\\n", not of the pattern ')


def test_the_reader_refuses_a_body_where_the_operation_takes_none() -> None:
    request = request_of("GET", ITEM, signed(), "{}")

    operation, refused = load().read_request(request, VERSION)

    assert operation == "getItem"
    assert refused == ["a body the operation takes none of"]


def test_the_reader_refuses_a_request_to_another_server() -> None:
    request = request_of("GET", f"https://api.example.com/spaces/{ID}", signed())

    operation, refused = load().read_request(request, VERSION)

    assert operation == ""
    assert refused == [
        f"GET https://api.example.com/spaces/{ID} is no operation of the document",
    ]


def test_the_reader_refuses_an_item_whose_size_is_words_and_whose_scan_it_doesnt_list() -> None:
    request = request_of("GET", f"https://api.xipdrive.com/items/{ID}", [])
    item = {
        **json.loads(answers.success(answers.operation("getItem")).body),
        "size_bytes": "big",
        "scan": "quarantined",
    }

    assert load().read_answer(request, 200, json.dumps(item)) == [
        "answer.scan fits none of its anyOf",
        "answer.size_bytes fits none of its anyOf",
    ]


def test_the_reader_refuses_a_status_the_operation_doesnt_give() -> None:
    request = request_of("GET", f"https://api.xipdrive.com/spaces/{ID}", [])

    assert load().read_answer(request, 418, "") == ["getSpace gives no 418"]


def test_the_reader_refuses_a_body_where_the_answer_carries_none() -> None:
    request = request_of("GET", CONTENT, [])

    assert load().read_answer(request, 302, "{}") == ["getFileContent's 302 carries no body"]


def test_the_reader_refuses_lines_unended_unreadable_or_of_no_kind_the_trail_gives() -> None:
    request = request_of("GET", "https://api.xipdrive.com/audit/events", [])

    assert load().read_answer(request, 200, '{"kind":"other"}') == [
        "the lines don't end with a line break"
    ]
    assert load().read_answer(request, 200, '{"kind":"other"}\n') == [
        "line 1 fits 0 of its oneOf, not one"
    ]
    broken = load().read_answer(request, 200, "not json\n")
    assert len(broken) == 1
    assert broken[0].startswith("line 1 is no JSON: ")


def test_the_reader_takes_one_of_a_set_and_refuses_none_or_two() -> None:
    document = load()

    assert document.check({"oneOf": [{"type": "string"}, {"type": "integer"}]}, 1, "value") == []
    assert document.check({"oneOf": [{"type": "string"}, {"type": "integer"}]}, 1.5, "value") == [
        "value fits 0 of its oneOf, not one"
    ]
    assert document.check({"oneOf": [{"type": "number"}, {"type": "integer"}]}, 1, "value") == [
        "value fits 2 of its oneOf, not one"
    ]


def test_the_reader_refuses_a_schema_keyword_it_doesnt_read() -> None:
    schema: dict[str, object] = {"not": {"type": "string"}}

    assert load().check(schema, "text", "value") == [
        "value: the contract reads no not, which its schema gives",
    ]


def test_the_reader_refuses_a_pattern_python_would_read_otherwise() -> None:
    # Python's . matches a carriage return and a line or paragraph separator, which ECMA-262's
    # doesn't, so a pattern with one outside a set is refused rather than read wrong.
    refused = load().check({"pattern": "^a.b$"}, "a-b", "value")

    assert refused == [
        "value: its pattern ^a.b$ doesn't compile: the specs read no . outside a set of characters",
    ]
