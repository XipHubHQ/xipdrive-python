from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WebhookTestEventData")


@_attrs_define
class WebhookTestEventData:
    """
    Attributes:
        webhook_endpoint_id (str):
    """

    webhook_endpoint_id: str

    def to_dict(self) -> dict[str, Any]:
        webhook_endpoint_id = self.webhook_endpoint_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "webhook_endpoint_id": webhook_endpoint_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        webhook_endpoint_id = d.pop("webhook_endpoint_id")

        webhook_test_event_data = cls(
            webhook_endpoint_id=webhook_endpoint_id,
        )

        return webhook_test_event_data
