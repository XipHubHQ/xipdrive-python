"""XipDrive, the client each call takes: it starts with a key, sends to the API's own address unless
given another, keeps its key to itself, names the version the SDK is generated from on every request,
keeps both through a copy, answers a refusal as the API's own error and raises on a status the
document doesn't give, and reads an answer that gains a member or a value."""

import json
from typing import Any

import pytest

from tests import answers
from tests.standin import Reply, StandIn, same
from xipdrive_sdk import API_VERSION, XipDrive, errors
from xipdrive_sdk.api.files import get_item, get_space
from xipdrive_sdk.models import APIError, Item, Space

SPACE = same(answers.success(answers.operation("getSpace")))


def client_of(key: str, stand_in: StandIn, **options: Any) -> XipDrive:
    """A client of key whose every request goes to the stand-in, with the options given."""
    return XipDrive(key, httpx_args={"transport": stand_in.transport}, **options)


def keys_of(stand_in: StandIn) -> list[list[str]]:
    """The Authorization each request to the stand-in sent, in their order."""
    return [request.headers.get_list("Authorization") for request in stand_in.requests]


def test_xipdrive_sends_to_the_apis_own_address_unless_given_another() -> None:
    own = StandIn(SPACE)
    other = StandIn(SPACE)

    get_space.sync(answers.ID, client=client_of("key-a", own))
    get_space.sync(answers.ID, client=client_of("key-a", other, base_url="https://api.example.com"))

    assert [str(request.url) for request in own.requests] == [
        f"https://api.xipdrive.com/spaces/{answers.ID}"
    ]
    assert [str(request.url) for request in other.requests] == [
        f"https://api.example.com/spaces/{answers.ID}"
    ]


def test_each_client_keeps_its_key_to_itself() -> None:
    a = StandIn(SPACE)
    b = StandIn(SPACE)

    get_space.sync(answers.ID, client=client_of("key-a", a))
    get_space.sync(answers.ID, client=client_of("key-b", b))

    assert keys_of(a) == [["Bearer key-a"]]
    assert keys_of(b) == [["Bearer key-b"]]


def test_each_request_names_the_version_the_sdk_is_generated_from() -> None:
    stand_in = StandIn(SPACE)

    get_space.sync(answers.ID, client=client_of("key-a", stand_in))

    assert stand_in.requests[0].headers.get_list("Xip-Version") == [API_VERSION]


def test_a_copy_with_more_headers_keeps_the_key_and_the_version() -> None:
    stand_in = StandIn(SPACE)
    copied = client_of("key-a", stand_in).with_headers({"X-Trace": "trace-1"})

    get_space.sync(answers.ID, client=copied)

    request = stand_in.requests[0]
    assert request.headers.get_list("Authorization") == ["Bearer key-a"]
    assert request.headers.get_list("Xip-Version") == [API_VERSION]
    assert request.headers.get_list("X-Trace") == ["trace-1"]


def test_xipdrive_shows_no_key_when_printed() -> None:
    xipdrive = XipDrive("xipdrive_key_live_example")

    assert repr(xipdrive) == "XipDrive(base_url='https://api.xipdrive.com')"


def test_a_refusal_is_the_apis_own_error() -> None:
    stand_in = StandIn(same(answers.refusal(401, "authentication_failed")))

    answer = get_space.sync_detailed(answers.ID, client=client_of("key-a", stand_in))

    assert answer.status_code == 401
    assert isinstance(answer.parsed, APIError)
    assert answer.parsed.error.code == "authentication_failed"
    assert answer.parsed.error.request_id == answers.REQUEST_ID


def test_a_status_the_document_doesnt_give_raises_unexpected_status() -> None:
    stand_in = StandIn(same(Reply(418)))

    with pytest.raises(errors.UnexpectedStatus):
        get_space.sync(answers.ID, client=client_of("key-a", stand_in))


def test_an_answer_that_gains_a_member_and_a_value_is_read() -> None:
    # The document's Additions rule: within a version, an answer may gain a member, and an open set
    # a new value. Here the item gains a member, and its scan is a state the SDK has never seen.
    item = json.loads(answers.success(answers.operation("getItem")).body)
    gained = {**item, "label": "new", "scan": "quarantined"}
    stand_in = StandIn(same(Reply(200, json.dumps(gained))))

    read = get_item.sync(answers.ID, client=client_of("key-a", stand_in))

    assert isinstance(read, Item)
    assert read.scan == "quarantined"
    assert read.id == item["id"]


def test_the_space_the_document_gives_is_read_whole() -> None:
    reply = answers.success(answers.operation("getSpace"))
    stand_in = StandIn(same(reply))

    space = get_space.sync(answers.ID, client=client_of("key-a", stand_in))

    assert isinstance(space, Space)
    assert space.id == json.loads(reply.body)["id"]
