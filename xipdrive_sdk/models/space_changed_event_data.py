from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SpaceChangedEventData")


@_attrs_define
class SpaceChangedEventData:
    """
    Attributes:
        space_id (str):
        seq (int):
        change_id (str):
        op (str):
        item_ids (list[str]):
        version_ids (list[str]):
        departed_ids (list[str]):
    """

    space_id: str
    seq: int
    change_id: str
    op: str
    item_ids: list[str]
    version_ids: list[str]
    departed_ids: list[str]

    def to_dict(self) -> dict[str, Any]:
        space_id = self.space_id

        seq = self.seq

        change_id = self.change_id

        op = self.op

        item_ids = self.item_ids

        version_ids = self.version_ids

        departed_ids = self.departed_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "space_id": space_id,
                "seq": seq,
                "change_id": change_id,
                "op": op,
                "item_ids": item_ids,
                "version_ids": version_ids,
                "departed_ids": departed_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        space_id = d.pop("space_id")

        seq = d.pop("seq")

        change_id = d.pop("change_id")

        op = d.pop("op")

        item_ids = cast(list[str], d.pop("item_ids"))

        version_ids = cast(list[str], d.pop("version_ids"))

        departed_ids = cast(list[str], d.pop("departed_ids"))

        space_changed_event_data = cls(
            space_id=space_id,
            seq=seq,
            change_id=change_id,
            op=op,
            item_ids=item_ids,
            version_ids=version_ids,
            departed_ids=departed_ids,
        )

        return space_changed_event_data
