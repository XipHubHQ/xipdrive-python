from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.autofill_sets_data_item_last_import_type_0 import (
        AutofillSetsDataItemLastImportType0,
    )


T = TypeVar("T", bound="AutofillSetsDataItem")


@_attrs_define
class AutofillSetsDataItem:
    """
    Attributes:
        id (str):
        name (str):
        key_keyword_id (str):
        keyword_ids (list[str]):
        row_count (int):
        last_import (AutofillSetsDataItemLastImportType0 | None):
        importing (bool): Whether an import of the set is running.
    """

    id: str
    name: str
    key_keyword_id: str
    keyword_ids: list[str]
    row_count: int
    last_import: AutofillSetsDataItemLastImportType0 | None
    importing: bool

    def to_dict(self) -> dict[str, Any]:
        from ..models.autofill_sets_data_item_last_import_type_0 import (
            AutofillSetsDataItemLastImportType0,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        key_keyword_id = self.key_keyword_id

        keyword_ids = self.keyword_ids

        row_count = self.row_count

        last_import: dict[str, Any] | None
        if isinstance(self.last_import, AutofillSetsDataItemLastImportType0):
            last_import = self.last_import.to_dict()
        else:
            last_import = self.last_import

        importing = self.importing

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "key_keyword_id": key_keyword_id,
                "keyword_ids": keyword_ids,
                "row_count": row_count,
                "last_import": last_import,
                "importing": importing,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.autofill_sets_data_item_last_import_type_0 import (
            AutofillSetsDataItemLastImportType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        key_keyword_id = d.pop("key_keyword_id")

        keyword_ids = cast(list[str], d.pop("keyword_ids"))

        row_count = d.pop("row_count")

        def _parse_last_import(data: object) -> AutofillSetsDataItemLastImportType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_import_type_0 = AutofillSetsDataItemLastImportType0.from_dict(data)

                return last_import_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AutofillSetsDataItemLastImportType0 | None, data)

        last_import = _parse_last_import(d.pop("last_import"))

        importing = d.pop("importing")

        autofill_sets_data_item = cls(
            id=id,
            name=name,
            key_keyword_id=key_keyword_id,
            keyword_ids=keyword_ids,
            row_count=row_count,
            last_import=last_import,
            importing=importing,
        )

        return autofill_sets_data_item
