from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RedeliverEvent")


@_attrs_define
class RedeliverEvent:
    """
    Attributes:
        webhook_endpoint_id (str | Unset):
    """

    webhook_endpoint_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        webhook_endpoint_id = self.webhook_endpoint_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if webhook_endpoint_id is not UNSET:
            field_dict["webhook_endpoint_id"] = webhook_endpoint_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        webhook_endpoint_id = d.pop("webhook_endpoint_id", UNSET)

        redeliver_event = cls(
            webhook_endpoint_id=webhook_endpoint_id,
        )

        return redeliver_event
