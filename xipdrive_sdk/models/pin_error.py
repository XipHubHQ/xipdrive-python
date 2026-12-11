from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.pin_error_error import PinErrorError


T = TypeVar("T", bound="PinError")


@_attrs_define
class PinError:
    """
    Attributes:
        error (PinErrorError):
    """

    error: PinErrorError

    def to_dict(self) -> dict[str, Any]:
        error = self.error.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pin_error_error import PinErrorError  # noqa: PLC0415

        d = dict(src_dict)
        error = PinErrorError.from_dict(d.pop("error"))

        pin_error = cls(
            error=error,
        )

        return pin_error
