from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AutofillImportFailureType0")


@_attrs_define
class AutofillImportFailureType0:
    """
    Attributes:
        code (str): Why the job failed: a code of the public API's errors, or one a job alone carries:
            - `autofill_import_invalid`: The file does not read as the set's rows; the job's `fault` names the first fault,
            with its line and column where it has them.
            - `transfer_too_large`: The file took longer to read than a job may take.
            - `archive_refused`: The zip holds more files and folders than an import reads, the zip or a file in it inflates
            past the bytes or the ratio allowed, or it is no archive it can read.
            - `import_index_invalid`: The index does not read as an import asks; the job's `fault` names the first line that
            breaks it, and nothing is made.
            - `import_index_missing`: The zip holds no file at the index's path; nothing is made.
            - `import_notes_forbidden`: The index brings notes that a key may not import; nothing is made.
            - `import_stopped`: A batch of files was refused, at the line the job's `stopped_line` gives, by the refusal
            `stopped_by` names; the files made before it stay.
    """

    code: str

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        autofill_import_failure_type_0 = cls(
            code=code,
        )

        return autofill_import_failure_type_0
