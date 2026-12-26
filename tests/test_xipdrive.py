"""XipDrive, the client each call takes: it starts with a key, sends to the API's own address unless
given another, keeps its key to itself, sends it without the spaces around it, refuses one no header
can carry without quoting it, names the version the SDK is generated from on every request, keeps
both through a copy, answers a refusal as the API's own error and raises on a status the document
doesn't give, and reads an answer that gains a member or a value."""

import json
import traceback
from typing import Any

import httpx
import pytest

from tests import answers
from tests.standin import Reply, StandIn, same
from xipdrive_sdk import API_VERSION, XipDrive, errors
from xipdrive_sdk.api.audit import list_audit_events
from xipdrive_sdk.api.files import get_file_content, get_item, get_space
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


@pytest.mark.parametrize("key", ["key-a\n", " key-a", "key-a\r\n", "\tkey-a "])
def test_a_key_goes_without_the_spaces_around_it(key: str) -> None:
    stand_in = StandIn(SPACE)
    client = client_of(key, stand_in)

    get_space.sync(answers.ID, client=client)
    get_space.sync(answers.ID, client=client.with_headers({"X-Trace": "trace-1"}))

    assert keys_of(stand_in) == [["Bearer key-a"], ["Bearer key-a"]]


@pytest.mark.parametrize(
    "key",
    ["xipdrive_key_\nlive_example", "xipdrive_key live_example", "xipdrive_key_live_exampl\u00e9"],
    ids=["a line break inside", "a space inside", "not ASCII"],
)
def test_a_key_no_header_can_carry_is_refused_and_quoted_by_no_error(key: str) -> None:
    with pytest.raises(ValueError) as refused:
        XipDrive(key)

    assert str(refused.value) == (
        "xipdrive: the API key holds a space, a line break or a non-ASCII character"
    )
    assert "live_" not in "".join(traceback.format_exception(refused.value))


@pytest.mark.parametrize("prefix", ["Bearer\n", " Bearer"], ids=["a line break", "a space first"])
def test_a_prefix_no_header_can_carry_is_refused_and_the_key_quoted_by_no_error(
    prefix: str,
) -> None:
    # Named, since a traceback shows the line that raised, as it's written.
    key = "xipdrive_key_live_example"

    with pytest.raises(ValueError, match="xipdrive: the key's prefix starts with") as refused:
        XipDrive(key, prefix=prefix)

    assert "live_" not in "".join(traceback.format_exception(refused.value))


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


def assert_holds_nothing(error: errors.UnreadableAnswer, name: str) -> None:
    """The error says the ruled words, chains nothing, and holds nothing of the answer, each of
    which carries the word signature."""
    assert str(error) == "The answer could not be read.", name
    assert error.__cause__ is None and error.__context__ is None, name
    assert "signature" not in repr((error.args, vars(error))), name


def test_an_answer_that_cant_be_read_is_quoted_by_no_error() -> None:
    item = answers.success(answers.operation("getItem")).body
    timeless = json.dumps({**json.loads(item), "created_at": "signature"})
    replies = {
        "a page": Reply(200, "<html>signature</html>", "text/html"),
        "text after its JSON": Reply(200, item + " signature"),
        "a bad date": Reply(200, timeless),
        "a member missing": Reply(200, json.dumps({"signature": "signature"})),
        "null": Reply(200, "null"),
        "nothing": Reply(200),
        "a status the document doesn't give": Reply(418, "signature", "text/plain"),
        "a refusal that is no JSON": Reply(500, "<html>signature</html>", "text/html"),
    }
    for name, reply in replies.items():
        with pytest.raises(errors.UnreadableAnswer) as raised:
            get_item.sync(answers.ID, client=client_of("key-a", StandIn(same(reply))))
        assert_holds_nothing(raised.value, name)


def test_a_page_in_place_of_the_audit_trail_cant_be_read() -> None:
    stand_in = StandIn(same(Reply(200, "<html>signature</html>", "text/html")))

    with pytest.raises(errors.UnreadableAnswer) as raised:
        list_audit_events.sync(client=client_of("key-a", stand_in))

    assert_holds_nothing(raised.value, "a page")


def test_a_download_with_no_redirect_it_can_read_is_an_error_that_quotes_nothing() -> None:
    replies = {
        "a page": Reply(200, "<html>signature</html>", "text/html"),
        "no address": Reply(302),
        "an address it can't parse": Reply(
            302, headers={"Location": "https://content.example.com:signature/1"}
        ),
    }
    for name, reply in replies.items():
        with pytest.raises(errors.UnreadableAnswer) as raised:
            get_file_content.sync(answers.ID, client=client_of("key-a", StandIn(same(reply))))
        assert_holds_nothing(raised.value, name)


def test_a_download_whose_connection_drops_raises_the_transports_own_error() -> None:
    def dropped(request: httpx.Request) -> Reply:
        raise httpx.RemoteProtocolError("Server disconnected", request=request)

    with pytest.raises(httpx.RemoteProtocolError):
        get_file_content.sync(answers.ID, client=client_of("key-a", StandIn(dropped)))
