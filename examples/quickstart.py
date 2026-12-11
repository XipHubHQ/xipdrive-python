"""Lists a team folder's folders and files, oldest first, a page at a time, with a key that reaches
the folder::

    XIPDRIVE_API_KEY=xipdrive_key_live_… XIPDRIVE_FOLDER_ID=… uv run python examples/quickstart.py
"""

import os
import sys
from collections.abc import Callable
from typing import TypeVar

from xipdrive_sdk import XipDrive
from xipdrive_sdk.api.files import list_folder_items
from xipdrive_sdk.models import APIError
from xipdrive_sdk.types import UNSET, Unset

T = TypeVar("T")


class Refused(Exception):
    """The API's refusal, which stops the quickstart: refusal is the APIError it answered."""

    def __init__(self, refusal: APIError) -> None:
        super().__init__(f"refused: {refusal.error.code}")
        self.refusal = refusal


def quickstart(xipdrive: XipDrive, folder_id: str, say: Callable[[str], None]) -> int:
    """Says each item of the folder, a page at a time, and answers how many it said. The API's
    refusal stops it, raised as Refused, which main prints."""
    said = 0
    cursor: str | Unset = UNSET
    while True:
        page = answered(list_folder_items.sync(folder_id, client=xipdrive, starting_after=cursor))
        for item in page.data:
            say(f"{item.type_}\t{item.id}\t{item.name}")
            said += 1
        if not page.has_more or page.next_cursor is None:
            return said
        cursor = page.next_cursor


def answered(answer: T | APIError | None) -> T:
    """The API's answer, or its refusal raised as Refused."""
    if isinstance(answer, APIError):
        raise Refused(answer)
    if answer is None:
        # XipDrive raises errors.UnexpectedStatus for a status the document doesn't give, so only a
        # client made to answer None for one gives None here.
        raise RuntimeError("the API answered with a status its document doesn't give")
    return answer


def main() -> None:
    """Runs the quickstart in your terminal, as this module's docstring shows."""
    xipdrive = XipDrive(os.environ["XIPDRIVE_API_KEY"])
    try:
        quickstart(xipdrive, os.environ["XIPDRIVE_FOLDER_ID"], print)
    except Refused as refused:
        sys.exit(str(refused))


if __name__ == "__main__":
    main()
