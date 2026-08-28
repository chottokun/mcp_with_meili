from unittest.mock import MagicMock

import pytest

from mcp_with_meili.client import MeiliClientWrapper


@pytest.fixture
def mock_meili_client() -> MagicMock:
    """Fixture providing a mocked meilisearch.Client."""
    mock_client = MagicMock()
    # Default index mock
    mock_index = MagicMock()
    mock_client.index.return_value = mock_index
    return mock_client


@pytest.fixture
def client_wrapper(mock_meili_client: MagicMock) -> MeiliClientWrapper:
    """Fixture providing MeiliClientWrapper with injected mock client."""
    wrapper = MeiliClientWrapper(url="http://localhost:7700", api_key="test_key")
    wrapper._client = mock_meili_client
    return wrapper
