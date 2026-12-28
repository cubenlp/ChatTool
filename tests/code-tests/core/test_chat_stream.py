import httpx
import pytest

from chattool.llm import Chat


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "chunk_prefix, done_prefix",
    [("data: ", "data: "), ("data:", "data: "), ("data: ", "data:")],
)
async def test_stream_data_spacing(chunk_prefix, done_prefix):
    def respond(request):
        body = "\n\n".join([
            'data: {"choices":[{"delta":{"content":"Hello"}}]}',
            chunk_prefix + '{"choices":[{"delta":{"content":" world"}}]}',
            done_prefix + "[DONE]",
            'data: {"choices":[{"delta":{"content":"extra"}}]}',
            "",
        ])
        return httpx.Response(200, text=body, headers={"Content-Type": "text/event-stream"})

    chat = Chat("Hi", api_key="test", api_base="https://example.org/v1", model="test")
    async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as client:
        chat._async_client = client
        chunks = [chunk.delta_content async for chunk in chat.async_get_response_stream()]

    assert chunks == ["Hello", " world"]
    assert chat.last_message == "Hello world"
