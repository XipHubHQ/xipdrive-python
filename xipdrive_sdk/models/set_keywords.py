from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.set_keywords_set_item import SetKeywordsSetItem


T = TypeVar("T", bound="SetKeywords")


@_attrs_define
class SetKeywords:
    """
    Attributes:
        set_ (list[SetKeywordsSetItem] | Unset): The values to set, each ending the one it replaces.
        clear (list[str] | Unset): The keywords whose values to clear.
    """

    set_: list[SetKeywordsSetItem] | Unset = UNSET
    clear: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        set_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.set_, Unset):
            set_ = []
            for set_item_data in self.set_:
                set_item = set_item_data.to_dict()
                set_.append(set_item)

        clear: list[str] | Unset = UNSET
        if not isinstance(self.clear, Unset):
            clear = self.clear

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if set_ is not UNSET:
            field_dict["set"] = set_
        if clear is not UNSET:
            field_dict["clear"] = clear

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_keywords_set_item import SetKeywordsSetItem  # noqa: PLC0415

        d = dict(src_dict)
        _set_ = d.pop("set", UNSET)
        set_: list[SetKeywordsSetItem] | Unset = UNSET
        if _set_ is not UNSET:
            set_ = []
            for set_item_data in _set_:
                set_item = SetKeywordsSetItem.from_dict(set_item_data)

                set_.append(set_item)

        clear = cast(list[str], d.pop("clear", UNSET))

        set_keywords = cls(
            set_=set_,
            clear=clear,
        )

        return set_keywords
