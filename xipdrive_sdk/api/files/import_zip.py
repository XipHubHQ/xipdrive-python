from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.import_ import Import
from ...models.import_zip import ImportZip
from ...types import Response


def _get_kwargs(
    *,
    body: ImportZip,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/imports",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | Import | None:
    if response.status_code == 202:
        response_202 = Import.from_dict(response.json())

        return response_202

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
) -> Response[APIError | Import]:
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
    *,
    client: AuthenticatedClient | Client,
    body: ImportZip,
    idempotency_key: str,
) -> Response[APIError | Import]:
    """Import a zip's files by its index

     Asks for the files of a zip in the key's folder or space to be made there, each of the type and with
    the keyword values its line of the zip's index gives, and answers `202` with the import's job. The
    index is a CSV file in the zip: its first row names its columns, `file`, the file's path in the zip,
    `type`, a document type of the team by its name, and any of the team's keywords by name. The job
    waits for the zip's virus check, then checks the whole index before it makes a file. It fills
    nothing from the team's autofill sets, so the index gives every value.

    Scope: `files`.

    Args:
        idempotency_key (str):
        body (ImportZip):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Import]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ImportZip,
    idempotency_key: str,
) -> APIError | Import | None:
    """Import a zip's files by its index

     Asks for the files of a zip in the key's folder or space to be made there, each of the type and with
    the keyword values its line of the zip's index gives, and answers `202` with the import's job. The
    index is a CSV file in the zip: its first row names its columns, `file`, the file's path in the zip,
    `type`, a document type of the team by its name, and any of the team's keywords by name. The job
    waits for the zip's virus check, then checks the whole index before it makes a file. It fills
    nothing from the team's autofill sets, so the index gives every value.

    Scope: `files`.

    Args:
        idempotency_key (str):
        body (ImportZip):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Import
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportZip,
    idempotency_key: str,
) -> Response[APIError | Import]:
    """Import a zip's files by its index

     Asks for the files of a zip in the key's folder or space to be made there, each of the type and with
    the keyword values its line of the zip's index gives, and answers `202` with the import's job. The
    index is a CSV file in the zip: its first row names its columns, `file`, the file's path in the zip,
    `type`, a document type of the team by its name, and any of the team's keywords by name. The job
    waits for the zip's virus check, then checks the whole index before it makes a file. It fills
    nothing from the team's autofill sets, so the index gives every value.

    Scope: `files`.

    Args:
        idempotency_key (str):
        body (ImportZip):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Import]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ImportZip,
    idempotency_key: str,
) -> APIError | Import | None:
    """Import a zip's files by its index

     Asks for the files of a zip in the key's folder or space to be made there, each of the type and with
    the keyword values its line of the zip's index gives, and answers `202` with the import's job. The
    index is a CSV file in the zip: its first row names its columns, `file`, the file's path in the zip,
    `type`, a document type of the team by its name, and any of the team's keywords by name. The job
    waits for the zip's virus check, then checks the whole index before it makes a file. It fills
    nothing from the team's autofill sets, so the index gives every value.

    Scope: `files`.

    Args:
        idempotency_key (str):
        body (ImportZip):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Import
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
