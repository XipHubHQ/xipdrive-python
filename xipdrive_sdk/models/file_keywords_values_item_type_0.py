from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.file_keywords_values_item_type_0_value_type_2 import (
        FileKeywordsValuesItemType0ValueType2,
    )


T = TypeVar("T", bound="FileKeywordsValuesItemType0")


@_attrs_define
class FileKeywordsValuesItemType0:
    """
    Attributes:
        keyword_id (str):
        name (str):
        kind (str):
        value (FileKeywordsValuesItemType0ValueType2 | float | str):
    """

    keyword_id: str
    name: str
    kind: str
    value: FileKeywordsValuesItemType0ValueType2 | float | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_keywords_values_item_type_0_value_type_2 import (
            FileKeywordsValuesItemType0ValueType2,  # noqa: PLC0415
        )

        keyword_id = self.keyword_id

        name = self.name

        kind = self.kind

        value: dict[str, Any] | float | str
        if isinstance(self.value, FileKeywordsValuesItemType0ValueType2):
            value = self.value.to_dict()
        else:
            value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "keyword_id": keyword_id,
                "name": name,
                "kind": kind,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_keywords_values_item_type_0_value_type_2 import (
            FileKeywordsValuesItemType0ValueType2,  # noqa: PLC0415
        )

        d = dict(src_dict)
        keyword_id = d.pop("keyword_id")

        name = d.pop("name")

        kind = d.pop("kind")

        def _parse_value(data: object) -> FileKeywordsValuesItemType0ValueType2 | float | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_2 = FileKeywordsValuesItemType0ValueType2.from_dict(data)

                return value_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FileKeywordsValuesItemType0ValueType2 | float | str, data)

        value = _parse_value(d.pop("value"))

        file_keywords_values_item_type_0 = cls(
            keyword_id=keyword_id,
            name=name,
            kind=kind,
            value=value,
        )

        return file_keywords_values_item_type_0
