from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.autofill_import_failure_type_0 import AutofillImportFailureType0
    from ..models.autofill_import_fault_type_0 import AutofillImportFaultType0


T = TypeVar("T", bound="AutofillImport")


@_attrs_define
class AutofillImport:
    """
    Attributes:
        id (str):
        state (str):
        failure (AutofillImportFailureType0 | None):
        fault (AutofillImportFaultType0 | None):
        row_count (int | None):
    """

    id: str
    state: str
    failure: AutofillImportFailureType0 | None
    fault: AutofillImportFaultType0 | None
    row_count: int | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.autofill_import_failure_type_0 import AutofillImportFailureType0  # noqa: PLC0415
        from ..models.autofill_import_fault_type_0 import AutofillImportFaultType0  # noqa: PLC0415

        id = self.id

        state = self.state

        failure: dict[str, Any] | None
        if isinstance(self.failure, AutofillImportFailureType0):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        fault: dict[str, Any] | None
        if isinstance(self.fault, AutofillImportFaultType0):
            fault = self.fault.to_dict()
        else:
            fault = self.fault

        row_count: int | None
        row_count = self.row_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "state": state,
                "failure": failure,
                "fault": fault,
                "row_count": row_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.autofill_import_failure_type_0 import AutofillImportFailureType0  # noqa: PLC0415
        from ..models.autofill_import_fault_type_0 import AutofillImportFaultType0  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        state = d.pop("state")

        def _parse_failure(data: object) -> AutofillImportFailureType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = AutofillImportFailureType0.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AutofillImportFailureType0 | None, data)

        failure = _parse_failure(d.pop("failure"))

        def _parse_fault(data: object) -> AutofillImportFaultType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fault_type_0 = AutofillImportFaultType0.from_dict(data)

                return fault_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AutofillImportFaultType0 | None, data)

        fault = _parse_fault(d.pop("fault"))

        def _parse_row_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        row_count = _parse_row_count(d.pop("row_count"))

        autofill_import = cls(
            id=id,
            state=state,
            failure=failure,
            fault=fault,
            row_count=row_count,
        )

        return autofill_import
