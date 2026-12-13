from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.file_keywords import FileKeywords
from ...models.set_type import SetType
from ...types import Response


def _get_kwargs(
    file_id: str,
    *,
    body: SetType,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/files/{file_id}/set-type".format(
            file_id=quote(str(file_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | FileKeywords | None:
    if response.status_code == 200:
        response_200 = FileKeywords.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = APIError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = APIError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = APIError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = APIError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = APIError.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = APIError.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = APIError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = APIError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[APIError | FileKeywords]:
    try:
        parsed = _parse_response(client=client, response=response)
    except errors.UnreadableAnswer:
        raise
    except Exception:
        # A parser's error holds the answer, as JSONDecodeError's doc holds its whole body.
        pass
    else:
        return Response(
            status_code=HTTPStatus(response.status_code),
            content=response.content,
            headers=response.headers,
            parsed=parsed,
        )
    # Raised outside the except block, so that the parser's error is no part of this one.
    raise errors.UnreadableAnswer(response.status_code)


def sync_detailed(
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetType,
    idempotency_key: str,
) -> Response[APIError | FileKeywords]:
    """Set a file's document type

     A file's type set, or taken off with a null `doc_type_id`, with values set in the same change,
    answered with every value the file then holds. The change is refused where a required keyword of the
    new type would hold no value, where the new type's rule has ended the file's time and the change
    does not confirm it with `confirm_ends_now`, and where the file is a declared record still locked.
    For a key made as an editor.

    Scope: `files`.

    Args:
        file_id (str):
        idempotency_key (str):
        body (SetType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | FileKeywords]
    """

    kwargs = _get_kwargs(
        file_id=file_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetType,
    idempotency_key: str,
) -> APIError | FileKeywords | None:
    """Set a file's document type

     A file's type set, or taken off with a null `doc_type_id`, with values set in the same change,
    answered with every value the file then holds. The change is refused where a required keyword of the
    new type would hold no value, where the new type's rule has ended the file's time and the change
    does not confirm it with `confirm_ends_now`, and where the file is a declared record still locked.
    For a key made as an editor.

    Scope: `files`.

    Args:
        file_id (str):
        idempotency_key (str):
        body (SetType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | FileKeywords
    """

    return sync_detailed(
        file_id=file_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetType,
    idempotency_key: str,
) -> Response[APIError | FileKeywords]:
    """Set a file's document type

     A file's type set, or taken off with a null `doc_type_id`, with values set in the same change,
    answered with every value the file then holds. The change is refused where a required keyword of the
    new type would hold no value, where the new type's rule has ended the file's time and the change
    does not confirm it with `confirm_ends_now`, and where the file is a declared record still locked.
    For a key made as an editor.

    Scope: `files`.

    Args:
        file_id (str):
        idempotency_key (str):
        body (SetType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | FileKeywords]
    """

    kwargs = _get_kwargs(
        file_id=file_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetType,
    idempotency_key: str,
) -> APIError | FileKeywords | None:
    """Set a file's document type

     A file's type set, or taken off with a null `doc_type_id`, with values set in the same change,
    answered with every value the file then holds. The change is refused where a required keyword of the
    new type would hold no value, where the new type's rule has ended the file's time and the change
    does not confirm it with `confirm_ends_now`, and where the file is a declared record still locked.
    For a key made as an editor.

    Scope: `files`.

    Args:
        file_id (str):
        idempotency_key (str):
        body (SetType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | FileKeywords
    """

    return (
        await asyncio_detailed(
            file_id=file_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
