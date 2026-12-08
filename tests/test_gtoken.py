from typing import Any, Callable
from unittest.mock import AsyncMock

import httpx
import pytest

from googletrans import gtoken
from googletrans.constants import TranslationError


@pytest.mark.asyncio
async def test_acquire_token(acquirer: gtoken.TokenAcquirer) -> None:
    text: str = "test"

    result: str = await acquirer.do(text)

    assert result


@pytest.mark.asyncio
async def test_acquire_token_ascii_less_than_2048(
    acquirer: gtoken.TokenAcquirer,
) -> None:
    text: str = "Ѐ"

    result: str = await acquirer.do(text)

    assert result


@pytest.mark.asyncio
async def test_acquire_token_ascii_matches_special_condition(
    acquirer: gtoken.TokenAcquirer,
) -> None:
    def unichar(i: int) -> str:
        return chr(i)

    text: str = unichar(55296) + unichar(56320)

    result: str = await acquirer.do(text)

    assert result


@pytest.mark.asyncio
async def test_acquire_token_ascii_else(acquirer: gtoken.TokenAcquirer) -> None:
    text: str = "가"

    result: str = await acquirer.do(text)

    assert result


@pytest.mark.asyncio
async def test_reuse_valid_token(acquirer: gtoken.TokenAcquirer) -> None:
    text: str = "test"

    first: str = await acquirer.do(text)
    second: str = await acquirer.do(text)

    assert first == second


def test_map_lazy_return(acquirer: gtoken.TokenAcquirer) -> None:
    value: bool = True

    func: Callable[[], Any] = acquirer._lazy(value)

    assert callable(func)
    assert func() == value


@pytest.mark.asyncio
async def test_acquire_token_missing_tkk_raises_descriptive_error() -> None:
    class MockResponse:
        status_code = 200
        text = "<html>no token here</html>"

    async with httpx.AsyncClient() as client:
        client.get = AsyncMock(return_value=MockResponse())
        acquirer = gtoken.TokenAcquirer(client=client)
        with pytest.raises(TranslationError) as exc_info:
            await acquirer.do("test")

    assert exc_info.value.status_code == 200
    assert "Failed to extract TKK token" in str(exc_info.value)
    assert "translate.googleapis.com" in str(exc_info.value)
