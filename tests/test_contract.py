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
from xipdrive_sdk.api.autofill import get_autofill_import, import_autofill_set, list_autofill_sets
from xipdrive_sdk.api.events import get_event, list_events, redeliver_event
from xipdrive_sdk.api.files import (
    complete_file_upload,
    create_file_upload,
    get_file_content,
    get_file_keywords,
    get_import,
    get_item,
    get_space,
    import_zip,
    list_doc_types,
    list_folder_items,
    list_keywords,
    list_space_items,
    set_file_keywords,
    set_file_type,
    sign_file_upload_parts,
)
from xipdrive_sdk.api.pinning import (
    complete_upload,
    create_upload,
    get_publication,
    sign_upload_parts,
)
from xipdrive_sdk.models import (
    APIError,
    CompleteFileUpload,
    CompleteFileUploadPartsItem,
    CompleteFileUploadValuesItem,
    CompleteUpload,
    CompleteUploadPartsItem,
    CreateUpload,
    ImportAutofill,
    ImportZip,
    RedeliverEvent,
    SetKeywords,
    SetKeywordsSetItem,
    SetType,
    SetTypeValuesItem,
    SignUploadParts,
    SpaceChangedEvent,
    WebhookTestEvent,
)

API_KEY = "xipdrive_key_live_example"

# A cursor, a second ID and an instant of the shapes the document takes.
CURSOR = "MjAyNi0xMS0wMlQxNDowNTowOS4xMjNafDAxSkNCNlM4RTlGMEcxSDJKM0s0TTVONlA3"
OTHER_ID = "01JCB8B2C3D4E5F6G7H8J9K0M1"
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
    "getFileKeywords": lambda xipdrive: get_file_keywords.sync(ID, client=xipdrive),
    "listKeywords": lambda xipdrive: list_keywords.sync(
        client=xipdrive, limit=50, starting_after=CURSOR
    ),
    "listDocTypes": lambda xipdrive: list_doc_types.sync(
        client=xipdrive, limit=50, ending_before=CURSOR
    ),
    "setFileKeywords": lambda xipdrive: set_file_keywords.sync(
        ID,
        client=xipdrive,
        body=SetKeywords(
            set_=[SetKeywordsSetItem(keyword_id=ID, value="LN20431")], clear=[OTHER_ID]
        ),
        idempotency_key="set-keywords-1",
    ),
    "setFileType": lambda xipdrive: set_file_type.sync(
        ID,
        client=xipdrive,
        body=SetType(doc_type_id=ID, values=[SetTypeValuesItem(keyword_id=ID, value="LN20431")]),
        idempotency_key="set-type-1",
    ),
    "createFileUpload": lambda xipdrive: create_file_upload.sync(
        client=xipdrive,
        body=CreateUpload(size_bytes=524288, media_type="text/plain"),
        idempotency_key="create-file-upload-1",
    ),
    "signFileUploadParts": lambda xipdrive: sign_file_upload_parts.sync(
        ID,
        client=xipdrive,
        body=SignUploadParts(part_numbers=[101, 102]),
        idempotency_key="sign-file-parts-1",
    ),
    "completeFileUpload": lambda xipdrive: complete_file_upload.sync(
        ID,
        client=xipdrive,
        body=CompleteFileUpload(
            name="notes.txt",
            parts=[CompleteFileUploadPartsItem(part_number=1, etag="etag-1")],
            doc_type_id=ID,
            values=[CompleteFileUploadValuesItem(keyword_id=ID, value="AC0001")],
        ),
        idempotency_key="complete-file-upload-1",
    ),
    "listAutofillSets": lambda xipdrive: list_autofill_sets.sync(
        client=xipdrive, limit=50, starting_after=CURSOR
    ),
    "importAutofillSet": lambda xipdrive: import_autofill_set.sync(
        ID,
        client=xipdrive,
        body=ImportAutofill(item_id=ID),
        idempotency_key="import-autofill-1",
    ),
    "getAutofillImport": lambda xipdrive: get_autofill_import.sync(ID, ID, client=xipdrive),
    "importZip": lambda xipdrive: import_zip.sync(
        client=xipdrive,
        body=ImportZip(file_id=ID, index="loans/index.csv"),
        idempotency_key="import-zip-1",
    ),
    "getImport": lambda xipdrive: get_import.sync(ID, client=xipdrive),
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

    assert not isinstance(answered, APIError), answered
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
