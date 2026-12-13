from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AutofillSetsDataItemLastImportType0")


@_attrs_define
class AutofillSetsDataItemLastImportType0:
    """
    Attributes:
        at (datetime.datetime):
        item_id (None | str): The file the rows came from; null where the key may not download it.
        row_count (int):
    """

    at: datetime.datetime
    item_id: None | str
    row_count: int

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        item_id: None | str
        item_id = self.item_id

        row_count = self.row_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "item_id": item_id,
                "row_count": row_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        def _parse_item_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item_id = _parse_item_id(d.pop("item_id"))

        row_count = d.pop("row_count")

        autofill_sets_data_item_last_import_type_0 = cls(
            at=at,
            item_id=item_id,
            row_count=row_count,
        )

        return autofill_sets_data_item_last_import_type_0
