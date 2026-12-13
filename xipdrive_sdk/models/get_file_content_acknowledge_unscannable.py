from typing import Literal

GetFileContentAcknowledgeUnscannable = Literal["false", "true"]

GET_FILE_CONTENT_ACKNOWLEDGE_UNSCANNABLE_VALUES: set[GetFileContentAcknowledgeUnscannable] = {
    "false",
    "true",
}


def check_get_file_content_acknowledge_unscannable(
    value: str,
) -> GetFileContentAcknowledgeUnscannable:
    if value in GET_FILE_CONTENT_ACKNOWLEDGE_UNSCANNABLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_FILE_CONTENT_ACKNOWLEDGE_UNSCANNABLE_VALUES!r}"
    )
