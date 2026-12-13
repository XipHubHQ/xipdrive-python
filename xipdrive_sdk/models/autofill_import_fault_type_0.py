from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AutofillImportFaultType0")


@_attrs_define
class AutofillImportFaultType0:
    """
    Attributes:
        line (int | None):
        column (int | None):
        reason (str):
        heading (None | str):
        text (None | str):
        why (None | str):
        keyword (None | str):
        earlier_line (int | None):
    """

    line: int | None
    column: int | None
    reason: str
    heading: None | str
    text: None | str
    why: None | str
    keyword: None | str
    earlier_line: int | None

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

        earlier_line: int | None
        earlier_line = self.earlier_line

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
                "earlier_line": earlier_line,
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

        def _parse_earlier_line(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        earlier_line = _parse_earlier_line(d.pop("earlier_line"))

        autofill_import_fault_type_0 = cls(
            line=line,
            column=column,
            reason=reason,
            heading=heading,
            text=text,
            why=why,
            keyword=keyword,
            earlier_line=earlier_line,
        )

        return autofill_import_fault_type_0
