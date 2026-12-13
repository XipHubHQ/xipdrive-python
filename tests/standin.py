"""The stand-in, which answers the SDK's requests in place of the API in the specs: an httpx
transport that keeps each request it is given, its body read, and answers it as its reply says.
Nothing it does reaches a network."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field

import httpx


@dataclass(frozen=True)
class Reply:
    """What the stand-in answers a request with: a status, a body or "" for none, the body's
    media type, and the headers the answer carries."""

    status: int
    body: str = ""
    media_type: str = "application/json"
    headers: Mapping[str, str] = field(default_factory=dict)


Answer = Callable[[httpx.Request], Reply]


class StandIn:
    """The stand-in, which a client takes as its transport: httpx_args={"transport": ...}."""

    def __init__(self, answer: Answer) -> None:
        # Each request the stand-in was given, in its order.
        self.requests: list[httpx.Request] = []
        self.answer = answer
        self.transport = httpx.MockTransport(self.handle)

    def handle(self, request: httpx.Request) -> httpx.Response:
        """Keeps the request, whose body the transport has read, and answers it."""
        self.requests.append(request)
        reply = self.answer(request)
        headers = {"Content-Type": reply.media_type} if reply.body else {}
        return httpx.Response(
            reply.status, headers={**headers, **reply.headers}, content=reply.body.encode()
        )


def same(reply: Reply) -> Answer:
    """An answer of one reply, whatever the request."""

    def answer(request: httpx.Request) -> Reply:
        return reply

    return answer
