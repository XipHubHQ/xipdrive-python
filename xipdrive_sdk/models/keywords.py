from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.keywords_data_item_type_0 import KeywordsDataItemType0
    from ..models.keywords_data_item_type_1 import KeywordsDataItemType1
    from ..models.keywords_data_item_type_2 import KeywordsDataItemType2
    from ..models.keywords_data_item_type_3 import KeywordsDataItemType3
    from ..models.keywords_data_item_type_4 import KeywordsDataItemType4


T = TypeVar("T", bound="Keywords")


@_attrs_define
class Keywords:
    """
    Attributes:
        data (list[KeywordsDataItemType0 | KeywordsDataItemType1 | KeywordsDataItemType2 | KeywordsDataItemType3 |
            KeywordsDataItemType4]):
        has_more (bool):
        next_cursor (None | str):
        previous_cursor (None | str):
    """

    data: list[
        KeywordsDataItemType0
        | KeywordsDataItemType1
        | KeywordsDataItemType2
        | KeywordsDataItemType3
        | KeywordsDataItemType4
    ]
    has_more: bool
    next_cursor: None | str
    previous_cursor: None | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.keywords_data_item_type_0 import KeywordsDataItemType0  # noqa: PLC0415
        from ..models.keywords_data_item_type_1 import KeywordsDataItemType1  # noqa: PLC0415
        from ..models.keywords_data_item_type_2 import KeywordsDataItemType2  # noqa: PLC0415
        from ..models.keywords_data_item_type_3 import KeywordsDataItemType3  # noqa: PLC0415

        data = []
        for data_item_data in self.data:
            data_item: dict[str, Any]
            if isinstance(data_item_data, KeywordsDataItemType0):
                data_item = data_item_data.to_dict()
            elif isinstance(data_item_data, KeywordsDataItemType1):
                data_item = data_item_data.to_dict()
            elif isinstance(data_item_data, KeywordsDataItemType2):
                data_item = data_item_data.to_dict()
            elif isinstance(data_item_data, KeywordsDataItemType3):
                data_item = data_item_data.to_dict()
            else:
                data_item = data_item_data.to_dict()

            data.append(data_item)

        has_more = self.has_more

        next_cursor: None | str
        next_cursor = self.next_cursor

        previous_cursor: None | str
        previous_cursor = self.previous_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "has_more": has_more,
                "next_cursor": next_cursor,
                "previous_cursor": previous_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.keywords_data_item_type_0 import KeywordsDataItemType0  # noqa: PLC0415
        from ..models.keywords_data_item_type_1 import KeywordsDataItemType1  # noqa: PLC0415
        from ..models.keywords_data_item_type_2 import KeywordsDataItemType2  # noqa: PLC0415
        from ..models.keywords_data_item_type_3 import KeywordsDataItemType3  # noqa: PLC0415
        from ..models.keywords_data_item_type_4 import KeywordsDataItemType4  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:

            def _parse_data_item(
                data: object,
            ) -> (
                KeywordsDataItemType0
                | KeywordsDataItemType1
                | KeywordsDataItemType2
                | KeywordsDataItemType3
                | KeywordsDataItemType4
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    data_item_type_0 = KeywordsDataItemType0.from_dict(data)

                    return data_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    data_item_type_1 = KeywordsDataItemType1.from_dict(data)

                    return data_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    data_item_type_2 = KeywordsDataItemType2.from_dict(data)

                    return data_item_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    data_item_type_3 = KeywordsDataItemType3.from_dict(data)

                    return data_item_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                data_item_type_4 = KeywordsDataItemType4.from_dict(data)

                return data_item_type_4

            data_item = _parse_data_item(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        def _parse_previous_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_cursor = _parse_previous_cursor(d.pop("previous_cursor"))

        keywords = cls(
            data=data,
            has_more=has_more,
            next_cursor=next_cursor,
            previous_cursor=previous_cursor,
        )

        return keywords
