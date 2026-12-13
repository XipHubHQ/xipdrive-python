from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ImportFaultType0")


@_attrs_define
class ImportFaultType0:
    """
    Attributes:
        line (int | None):
        column (int | None):
        reason (str):
        heading (None | str):
        text (None | str):
        why (None | str):
        keyword (None | str):
        type_ (None | str):
        limit (int | None):
    """

    line: int | None
    column: int | None
    reason: str
    heading: None | str
    text: None | str
    why: None | str
    keyword: None | str
    type_: None | str
    limit: int | None

    def to_dict(self) -> dict[str, Any]:
        line: int | None
        line = self.line

        column: int | None
        column = self.column

        reason = self.reason

        heading: None | str
        heading = self.heading

        text: None | str
        text = self.text

        why: None | str
        why = self.why

        keyword: None | str
        keyword = self.keyword

        type_: None | str
        type_ = self.type_

        limit: int | None
        limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "line": line,
                "column": column,
                "reason": reason,
                "heading": heading,
                "text": text,
                "why": why,
                "keyword": keyword,
                "type": type_,
                "limit": limit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_line(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        line = _parse_line(d.pop("line"))

        def _parse_column(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        column = _parse_column(d.pop("column"))

        reason = d.pop("reason")

        def _parse_heading(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        heading = _parse_heading(d.pop("heading"))

        def _parse_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        text = _parse_text(d.pop("text"))

        def _parse_why(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        why = _parse_why(d.pop("why"))

        def _parse_keyword(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        keyword = _parse_keyword(d.pop("keyword"))

        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))

        def _parse_limit(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        limit = _parse_limit(d.pop("limit"))

        import_fault_type_0 = cls(
            line=line,
            column=column,
            reason=reason,
            heading=heading,
            text=text,
            why=why,
            keyword=keyword,
            type_=type_,
            limit=limit,
        )

        return import_fault_type_0
