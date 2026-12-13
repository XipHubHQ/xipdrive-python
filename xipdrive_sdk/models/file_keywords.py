from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.file_keywords_values_item_type_0 import FileKeywordsValuesItemType0
    from ..models.file_keywords_values_item_type_1 import FileKeywordsValuesItemType1


T = TypeVar("T", bound="FileKeywords")


@_attrs_define
class FileKeywords:
    """
    Attributes:
        values (list[FileKeywordsValuesItemType0 | FileKeywordsValuesItemType1]):
    """

    values: list[FileKeywordsValuesItemType0 | FileKeywordsValuesItemType1]

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_keywords_values_item_type_0 import FileKeywordsValuesItemType0  # noqa: PLC0415

        values = []
        for values_item_data in self.values:
            values_item: dict[str, Any]
            if isinstance(values_item_data, FileKeywordsValuesItemType0):
                values_item = values_item_data.to_dict()
            else:
                values_item = values_item_data.to_dict()

            values.append(values_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_keywords_values_item_type_0 import FileKeywordsValuesItemType0  # noqa: PLC0415
        from ..models.file_keywords_values_item_type_1 import FileKeywordsValuesItemType1  # noqa: PLC0415

        d = dict(src_dict)
        values = []
        _values = d.pop("values")
        for values_item_data in _values:

            def _parse_values_item(
                data: object,
            ) -> FileKeywordsValuesItemType0 | FileKeywordsValuesItemType1:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    values_item_type_0 = FileKeywordsValuesItemType0.from_dict(data)

                    return values_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                values_item_type_1 = FileKeywordsValuesItemType1.from_dict(data)

                return values_item_type_1

            values_item = _parse_values_item(values_item_data)

            values.append(values_item)

        file_keywords = cls(
            values=values,
        )

        return file_keywords
