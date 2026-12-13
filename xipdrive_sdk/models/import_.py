from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.import_failure_type_0 import ImportFailureType0
    from ..models.import_fault_type_0 import ImportFaultType0
    from ..models.import_unnamed_type_0 import ImportUnnamedType0


T = TypeVar("T", bound="Import")


@_attrs_define
class Import:
    """
    Attributes:
        id (str):
        state (str):
        lines (int | None):
        made (int):
        skipped (int):
        unnamed (ImportUnnamedType0 | None):
        fault (ImportFaultType0 | None):
        stopped_line (int | None):
        stopped_by (None | str): The code of the refusal that stopped the import, told as `failure.code` is.
        failure (ImportFailureType0 | None):
    """

    id: str
    state: str
    lines: int | None
    made: int
    skipped: int
    unnamed: ImportUnnamedType0 | None
    fault: ImportFaultType0 | None
    stopped_line: int | None
    stopped_by: None | str
    failure: ImportFailureType0 | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.import_failure_type_0 import ImportFailureType0  # noqa: PLC0415
        from ..models.import_fault_type_0 import ImportFaultType0  # noqa: PLC0415
        from ..models.import_unnamed_type_0 import ImportUnnamedType0  # noqa: PLC0415

        id = self.id

        state = self.state

        lines: int | None
        lines = self.lines

        made = self.made

        skipped = self.skipped

        unnamed: dict[str, Any] | None
        if isinstance(self.unnamed, ImportUnnamedType0):
            unnamed = self.unnamed.to_dict()
        else:
            unnamed = self.unnamed

        fault: dict[str, Any] | None
        if isinstance(self.fault, ImportFaultType0):
            fault = self.fault.to_dict()
        else:
            fault = self.fault

        stopped_line: int | None
        stopped_line = self.stopped_line

        stopped_by: None | str
        stopped_by = self.stopped_by

        failure: dict[str, Any] | None
        if isinstance(self.failure, ImportFailureType0):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "state": state,
                "lines": lines,
                "made": made,
                "skipped": skipped,
                "unnamed": unnamed,
                "fault": fault,
                "stopped_line": stopped_line,
                "stopped_by": stopped_by,
                "failure": failure,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_failure_type_0 import ImportFailureType0  # noqa: PLC0415
        from ..models.import_fault_type_0 import ImportFaultType0  # noqa: PLC0415
        from ..models.import_unnamed_type_0 import ImportUnnamedType0  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        state = d.pop("state")

        def _parse_lines(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        lines = _parse_lines(d.pop("lines"))

        made = d.pop("made")

        skipped = d.pop("skipped")

        def _parse_unnamed(data: object) -> ImportUnnamedType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unnamed_type_0 = ImportUnnamedType0.from_dict(data)

                return unnamed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ImportUnnamedType0 | None, data)

        unnamed = _parse_unnamed(d.pop("unnamed"))

        def _parse_fault(data: object) -> ImportFaultType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fault_type_0 = ImportFaultType0.from_dict(data)

                return fault_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ImportFaultType0 | None, data)

        fault = _parse_fault(d.pop("fault"))

        def _parse_stopped_line(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        stopped_line = _parse_stopped_line(d.pop("stopped_line"))

        def _parse_stopped_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stopped_by = _parse_stopped_by(d.pop("stopped_by"))

        def _parse_failure(data: object) -> ImportFailureType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = ImportFailureType0.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ImportFailureType0 | None, data)

        failure = _parse_failure(d.pop("failure"))

        import_ = cls(
            id=id,
            state=state,
            lines=lines,
            made=made,
            skipped=skipped,
            unnamed=unnamed,
            fault=fault,
            stopped_line=stopped_line,
            stopped_by=stopped_by,
            failure=failure,
        )

        return import_
