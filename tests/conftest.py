import math
import time
from unittest.mock import AsyncMock

import httpx
import pytest

from googletrans import Translator, gtoken


@pytest.fixture(scope="function")
async def translator():
    async with Translator() as t:
        yield t


@pytest.fixture(scope="function")
async def acquirer():
    now = math.floor(int(time.time() * 1000) / 3600000.0)

    class MockResponse:
        status_code = 200
        text = f"<html><script>tkk:'{now}.123456'</script></html>"

    async with httpx.AsyncClient(http2=True) as client:
        client.get = AsyncMock(return_value=MockResponse())
        yield gtoken.TokenAcquirer(client=client)
