from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.autofill_import import AutofillImport
from ...types import Response


def _get_kwargs(
    set_id: str,
    job_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/autofill-sets/{set_id}/imports/{job_id}".format(
            set_id=quote(str(set_id), safe=""),
            job_id=quote(str(job_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | AutofillImport | None:
    if response.status_code == 200:
        response_200 = AutofillImport.from_dict(response.json())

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
) -> Response[APIError | AutofillImport]:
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
    set_id: str,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[APIError | AutofillImport]:
    """Read an autofill import

     The key's own import of the set as it stands: `importing` until it is `done`, with the `row_count`
    it read, or `failed`, having changed nothing, with the first `fault` where the file was at fault.

    Scope: `records`.

    Args:
        set_id (str):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | AutofillImport]
    """

    kwargs = _get_kwargs(
        set_id=set_id,
        job_id=job_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    set_id: str,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> APIError | AutofillImport | None:
    """Read an autofill import

     The key's own import of the set as it stands: `importing` until it is `done`, with the `row_count`
    it read, or `failed`, having changed nothing, with the first `fault` where the file was at fault.

    Scope: `records`.

    Args:
        set_id (str):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | AutofillImport
    """

    return sync_detailed(
        set_id=set_id,
        job_id=job_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    set_id: str,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[APIError | AutofillImport]:
    """Read an autofill import

     The key's own import of the set as it stands: `importing` until it is `done`, with the `row_count`
    it read, or `failed`, having changed nothing, with the first `fault` where the file was at fault.

    Scope: `records`.

    Args:
        set_id (str):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | AutofillImport]
    """

    kwargs = _get_kwargs(
        set_id=set_id,
        job_id=job_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    set_id: str,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> APIError | AutofillImport | None:
    """Read an autofill import

     The key's own import of the set as it stands: `importing` until it is `done`, with the `row_count`
    it read, or `failed`, having changed nothing, with the first `fault` where the file was at fault.

    Scope: `records`.

    Args:
        set_id (str):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | AutofillImport
    """

    return (
        await asyncio_detailed(
            set_id=set_id,
            job_id=job_id,
            client=client,
        )
    ).parsed
