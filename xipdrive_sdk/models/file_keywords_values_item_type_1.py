from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="FileKeywordsValuesItemType1")


@_attrs_define
class FileKeywordsValuesItemType1:
    """
    Attributes:
        keyword_id (str):
        name (str):
        kind (str):
        masked (str): The value's last characters, as many as its keyword's mask shows.
    """

    keyword_id: str
    name: str
    kind: str
    masked: str

    def to_dict(self) -> dict[str, Any]:
        keyword_id = self.keyword_id

        name = self.name

        kind = self.kind

        masked = self.masked

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "keyword_id": keyword_id,
                "name": name,
                "kind": kind,
                "masked": masked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        keyword_id = d.pop("keyword_id")

        name = d.pop("name")

        kind = d.pop("kind")

        masked = d.pop("masked")

        file_keywords_values_item_type_1 = cls(
            keyword_id=keyword_id,
            name=name,
            kind=kind,
            masked=masked,
        )

        return file_keywords_values_item_type_1
