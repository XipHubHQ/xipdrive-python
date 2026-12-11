"""The quickstart, walked against a stand-in of the API that answers as the document says: it lists
a folder's items a page at a time and only reads, and each request it sends is read against the
document, as each answer the stand-in gives is."""

import json

import httpx
import pytest

from examples.quickstart import Refused, quickstart
from tests import answers
from tests.answers import ID
from tests.contract import load
from tests.standin import Reply, StandIn
from xipdrive_sdk import API_VERSION, XipDrive

API_KEY = "xipdrive_key_live_example"

FIRST = json.loads(answers.success(answers.operation("listFolderItems")).body)
SECOND = {**FIRST, "has_more": False, "next_cursor": None}


class API:
    """The API as the quickstart finds it: a folder of two pages of items, the first naming the
    cursor of the second."""

    def __init__(self) -> None:
        # What the document refuses in each answer the stand-in gave.
        self.refused: list[str] = []

    def answer(self, request: httpx.Request) -> Reply:
        """Answers a request as the API would, and reads the answer against the document."""
        if request.method != "GET" or request.url.path != f"/folders/{ID}/items":
            return answers.refusal(404, "not_found")
        page = SECOND if request.url.params.get("starting_after") == FIRST["next_cursor"] else FIRST
        reply = Reply(200, json.dumps(page))
        self.refused += load().read_answer(request, reply.status, reply.body)
        return reply


def test_the_quickstart_says_each_item_of_each_page_and_reads_only() -> None:
    api = API()
    stand_in = StandIn(api.answer)
    xipdrive = XipDrive(API_KEY, httpx_args={"transport": stand_in.transport})
    said: list[str] = []

    count = quickstart(xipdrive, ID, said.append)

    items = FIRST["data"] + SECOND["data"]
    assert count == len(items)
    assert said == [f"{item['type']}\t{item['id']}\t{item['name']}" for item in items]
    assert [request.method for request in stand_in.requests] == ["GET", "GET"]
    assert [request.url.params.get("starting_after") for request in stand_in.requests] == [
        None,
        FIRST["next_cursor"],
    ]
    for request in stand_in.requests:
        assert load().read_request(request, API_VERSION) == ("listFolderItems", [])
    assert api.refused == []


def test_a_refusal_stops_the_quickstart_as_the_apis_own() -> None:
    stand_in = StandIn(lambda request: answers.refusal(404, "not_found"))
    xipdrive = XipDrive(API_KEY, httpx_args={"transport": stand_in.transport})
    said: list[str] = []

    with pytest.raises(Refused) as stopped:
        quickstart(xipdrive, ID, said.append)

    assert said == []
    assert stopped.value.refusal.error.code == "not_found"
    assert len(stand_in.requests) == 1
