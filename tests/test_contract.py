"""Each of the SDK's calls sends the request the API's document asks for: its method and path on the
document's server, the key as a bearer token, the version, and every parameter and body as the
document's schemas take them. The calls are typed by the SDK, so mypy passes them only as the
generated code allows, and each request they send is read against the document itself, as each
answer the stand-in gives is: the example the document gives that answer. Each event the document
posts is typed by the SDK as the model its schema names, which reads the event as the document gives
it."""

from collections.abc import Callable

import pytest

from tests import answers
from tests.answers import ID
from tests.contract import Operation, load
from tests.standin import StandIn, same
from xipdrive_sdk import API_VERSION, XipDrive
from xipdrive_sdk.api.audit import get_audit_public_key, list_audit_events
from xipdrive_sdk.api.events import get_event, list_events, redeliver_event
from xipdrive_sdk.api.files import (
    get_file_content,
    get_item,
    get_space,
    list_folder_items,
    list_space_items,
)
from xipdrive_sdk.api.pinning import (
    add_pin,
    complete_upload,
    create_upload,
    get_pin,
    get_publication,
    list_pins,
    remove_pin,
    replace_pin,
    sign_upload_parts,
)
from xipdrive_sdk.models import (
    APIError,
    CompleteUpload,
    CompleteUploadPartsItem,
    CreateUpload,
    Pin,
    PinError,
    RedeliverEvent,
    SignUploadParts,
    SpaceChangedEvent,
    WebhookTestEvent,
)

API_KEY = "xipdrive_key_live_example"

# A cursor, a content ID and an instant of the shapes the document takes.
CURSOR = "MjAyNi0xMS0wMlQxNDowNTowOS4xMjNafDAxSkNCNlM4RTlGMEcxSDJKM0s0TTVONlA3"
CONTENT_ID = "bafybeigdyrzt5sfp7udm7hu76uh7y26nf3efuylqabf3oclgtqy55fbzdi"
INSTANT = "2026-11-02T14:05:09.123Z"

# One call of each operation, by its operation id, with arguments the document takes: each answers
# what its call answered.
CALLS: dict[str, Callable[[XipDrive], object]] = {
    "getSpace": lambda xipdrive: get_space.sync(ID, client=xipdrive),
    "listSpaceItems": lambda xipdrive: list_space_items.sync(
        ID, client=xipdrive, limit=50, starting_after=CURSOR
    ),
    "listFolderItems": lambda xipdrive: list_folder_items.sync(
        ID, client=xipdrive, limit=50, ending_before=CURSOR
    ),
    "getItem": lambda xipdrive: get_item.sync(ID, client=xipdrive),
    "getFileContent": lambda xipdrive: get_file_content.sync(
        ID, client=xipdrive, acknowledge_unscannable="true"
    ),
    "listAuditEvents": lambda xipdrive: list_audit_events.sync(client=xipdrive, after=40, limit=2),
    "getAuditPublicKey": lambda xipdrive: get_audit_public_key.sync(client=xipdrive),
    "listEvents": lambda xipdrive: list_events.sync(
        client=xipdrive,
        limit=20,
        starting_after=CURSOR,
        type_="space.changed",
        created_at_gte=INSTANT,
        created_at_lt=INSTANT,
    ),
    "getEvent": lambda xipdrive: get_event.sync(ID, client=xipdrive),
    "redeliverEvent": lambda xipdrive: redeliver_event.sync(
        ID,
        client=xipdrive,
        body=RedeliverEvent(webhook_endpoint_id=ID),
        idempotency_key="redeliver-1",
    ),
    "createUpload": lambda xipdrive: create_upload.sync(
        client=xipdrive,
        body=CreateUpload(size_bytes=2483117, media_type="application/pdf"),
        idempotency_key="create-upload-1",
    ),
    "signUploadParts": lambda xipdrive: sign_upload_parts.sync(
        ID,
        client=xipdrive,
        body=SignUploadParts(part_numbers=[1, 2]),
        idempotency_key="sign-parts-1",
    ),
    "completeUpload": lambda xipdrive: complete_upload.sync(
        ID,
        client=xipdrive,
        body=CompleteUpload(
            name="Q3 board pack.pdf",
            parts=[CompleteUploadPartsItem(part_number=1, etag="etag-1")],
        ),
        idempotency_key="complete-upload-1",
    ),
    "getPublication": lambda xipdrive: get_publication.sync(ID, client=xipdrive),
    "listPins": lambda xipdrive: list_pins.sync(
        client=xipdrive,
        cid=CONTENT_ID,
        name="board",
        match="partial",
        status="queued,pinned",
        before=INSTANT,
        after=INSTANT,
        limit=10,
        meta='{"team": "board"}',
    ),
    "addPin": lambda xipdrive: add_pin.sync(client=xipdrive, body=Pin(cid=CONTENT_ID, name="a")),
    "getPin": lambda xipdrive: get_pin.sync(ID, client=xipdrive),
    "replacePin": lambda xipdrive: replace_pin.sync(
        ID, client=xipdrive, body=Pin(cid=CONTENT_ID, origins=["/ip4/203.0.113.7/tcp/4001"])
    ),
    "removePin": lambda xipdrive: remove_pin.sync(ID, client=xipdrive),
}


def test_the_sdk_has_a_call_for_every_operation_the_document_names_and_no_other() -> None:
    assert sorted(CALLS) == sorted(operation.id for operation in load().operations)


def test_the_sdk_names_the_version_the_document_is_the_one_xip_version_takes() -> None:
    document = load()

    assert API_VERSION == document.version
    for operation in document.operations:
        assert document.version_refused(operation, API_VERSION) == [], operation.id


@pytest.mark.parametrize("operation", load().operations, ids=lambda operation: operation.id)
def test_each_call_sends_its_request_as_the_document_asks(operation: Operation) -> None:
    reply = answers.success(operation)
    stand_in = StandIn(same(reply))
    xipdrive = XipDrive(API_KEY, httpx_args={"transport": stand_in.transport})

    answered = CALLS[operation.id](xipdrive)

    assert not isinstance(answered, APIError | PinError), answered
    assert len(stand_in.requests) == 1, stand_in.requests
    request = stand_in.requests[0]
    assert request.headers.get_list("Authorization") == [f"Bearer {API_KEY}"]
    assert load().read_request(request, API_VERSION) == (operation.id, [])
    assert load().read_answer(request, operation.success, reply.body) == []


def test_a_file_content_answer_is_the_redirect_with_the_signed_address_in_its_headers() -> None:
    stand_in = StandIn(same(answers.success(answers.operation("getFileContent"))))
    xipdrive = XipDrive(API_KEY, httpx_args={"transport": stand_in.transport})

    answer = get_file_content.sync_detailed(ID, client=xipdrive)

    assert answer.status_code == 302
    assert answer.headers["Location"] == answers.SIGNED_ADDRESS
    assert [request.url.params["acknowledge_unscannable"] for request in stand_in.requests] == [
        "false"
    ]


def test_the_audit_trail_is_answered_as_its_lines() -> None:
    reply = answers.success(answers.operation("listAuditEvents"))
    stand_in = StandIn(same(reply))
    xipdrive = XipDrive(API_KEY, httpx_args={"transport": stand_in.transport})

    lines = list_audit_events.sync(client=xipdrive)

    assert lines == reply.body
    assert len(lines.splitlines()) == 2


@pytest.mark.parametrize("name", ["space.changed", "webhook.test"])
def test_each_event_the_document_posts_is_the_model_its_schema_names(name: str) -> None:
    document = load()
    schema = document.webhooks[name]
    event = document.webhook_example(name)
    model: type[SpaceChangedEvent | WebhookTestEvent] = (
        SpaceChangedEvent if name == "space.changed" else WebhookTestEvent
    )

    read = model.from_dict(event)

    assert document.check(schema, event, name) == []
    assert read.id == event["id"]
    assert read.type_ == name
    assert read.api_version == API_VERSION
