from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import APIError
from ...models.autofill_import import AutofillImport
from ...models.import_autofill import ImportAutofill
from ...types import Response


def _get_kwargs(
    set_id: str,
    *,
    body: ImportAutofill,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/autofill-sets/{set_id}/import".format(
            set_id=quote(str(set_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIError | AutofillImport | None:
    if response.status_code == 202:
        response_202 = AutofillImport.from_dict(response.json())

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
    *,
    client: AuthenticatedClient | Client,
    body: ImportAutofill,
    idempotency_key: str,
) -> Response[APIError | AutofillImport]:
    """Replace an autofill set's rows from a file

     Asks the set to take its rows from a CSV file the key's folder or space gives it to download,
    replacing every row it holds, and answers `202` with the import's job. The job waits for the file's
    virus check, then reads the whole file or changes nothing; read it with `getAutofillImport`.

    Scope: `records`.

    Args:
        set_id (str):
        idempotency_key (str):
        body (ImportAutofill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | AutofillImport]
    """

    kwargs = _get_kwargs(
        set_id=set_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    set_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ImportAutofill,
    idempotency_key: str,
) -> APIError | AutofillImport | None:
    """Replace an autofill set's rows from a file

     Asks the set to take its rows from a CSV file the key's folder or space gives it to download,
    replacing every row it holds, and answers `202` with the import's job. The job waits for the file's
    virus check, then reads the whole file or changes nothing; read it with `getAutofillImport`.

    Scope: `records`.

    Args:
        set_id (str):
        idempotency_key (str):
        body (ImportAutofill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | AutofillImport
    """

    return sync_detailed(
        set_id=set_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    set_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ImportAutofill,
    idempotency_key: str,
) -> Response[APIError | AutofillImport]:
    """Replace an autofill set's rows from a file

     Asks the set to take its rows from a CSV file the key's folder or space gives it to download,
    replacing every row it holds, and answers `202` with the import's job. The job waits for the file's
    virus check, then reads the whole file or changes nothing; read it with `getAutofillImport`.

    Scope: `records`.

    Args:
        set_id (str):
        idempotency_key (str):
        body (ImportAutofill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIError | AutofillImport]
    """

    kwargs = _get_kwargs(
        set_id=set_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    set_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ImportAutofill,
    idempotency_key: str,
) -> APIError | AutofillImport | None:
    """Replace an autofill set's rows from a file

     Asks the set to take its rows from a CSV file the key's folder or space gives it to download,
    replacing every row it holds, and answers `202` with the import's job. The job waits for the file's
    virus check, then reads the whole file or changes nothing; read it with `getAutofillImport`.

    Scope: `records`.

    Args:
        set_id (str):
        idempotency_key (str):
        body (ImportAutofill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIError | AutofillImport
    """

    return (
        await asyncio_detailed(
            set_id=set_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
