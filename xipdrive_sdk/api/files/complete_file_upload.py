from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.complete_file_upload import CompleteFileUpload
from ...models.item import Item
from ...types import Response


def _get_kwargs(
    upload_id: str,
    *,
    body: CompleteFileUpload,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/file-uploads/{upload_id}/complete".format(
            upload_id=quote(str(upload_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | Item | None:
    if response.status_code == 201:
        response_201 = Item.from_dict(response.json())

        return response_201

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
) -> Response[APIError | Item]:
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
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteFileUpload,
    idempotency_key: str,
) -> Response[APIError | Item]:
    """Complete an upload into a file

     The file made in the key's folder or space, `scan` `unscanned` until the virus check has answered.
    It is made of the type and holds the values the request names, held as `setFileType` holds them: a
    type named needs a value for each of its required keywords. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (CompleteFileUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Item]
    """

    kwargs = _get_kwargs(
        upload_id=upload_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteFileUpload,
    idempotency_key: str,
) -> APIError | Item | None:
    """Complete an upload into a file

     The file made in the key's folder or space, `scan` `unscanned` until the virus check has answered.
    It is made of the type and holds the values the request names, held as `setFileType` holds them: a
    type named needs a value for each of its required keywords. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (CompleteFileUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Item
    """

    return sync_detailed(
        upload_id=upload_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteFileUpload,
    idempotency_key: str,
) -> Response[APIError | Item]:
    """Complete an upload into a file

     The file made in the key's folder or space, `scan` `unscanned` until the virus check has answered.
    It is made of the type and holds the values the request names, held as `setFileType` holds them: a
    type named needs a value for each of its required keywords. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (CompleteFileUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | Item]
    """

    kwargs = _get_kwargs(
        upload_id=upload_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteFileUpload,
    idempotency_key: str,
) -> APIError | Item | None:
    """Complete an upload into a file

     The file made in the key's folder or space, `scan` `unscanned` until the virus check has answered.
    It is made of the type and holds the values the request names, held as `setFileType` holds them: a
    type named needs a value for each of its required keywords. For a key made as an editor.

    Scope: `files`.

    Args:
        upload_id (str):
        idempotency_key (str):
        body (CompleteFileUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | Item
    """

    return (
        await asyncio_detailed(
            upload_id=upload_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
