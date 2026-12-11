from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PinRequestInfo")


@_attrs_define
class PinRequestInfo:
    """
    Attributes:
        status_details (str): Of a failed request, the code of why: one of `NOT_A_FILE`, `PUBLISH_TOO_LARGE`,
            `CONTENT_NOT_CLEAN`, `STRUCTURE_NOT_PUBLISHED`, `INSUFFICIENT_FUNDS`, `SHARING_POLICY`, `HELD`,
            `PUBLISH_UNDER_TEAM_KEY`, `PUBLISHING_UNAVAILABLE`, `INSUFFICIENT_SCOPE`, `NOT_FOUND`, `UPLOAD_TOO_LARGE`,
            `UPLOAD_INCOMPLETE`, `UPLOAD_MISMATCH`, `UPLOAD_NOT_RECEIVING`.
    """

    status_details: str

    def to_dict(self) -> dict[str, Any]:
        status_details = self.status_details

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status_details": status_details,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status_details = d.pop("status_details")

        pin_request_info = cls(
            status_details=status_details,
        )

        return pin_request_info
