from unittest.mock import MagicMock, patch

from mcp_with_meili.server import mcp, search_documents


def test_server_tools_registration():
    """Verify all expected tools are registered on the FastMCP/MCPServer instance."""
    if hasattr(mcp, "_tool_manager"):
        tools = [tool.name for tool in mcp._tool_manager.list_tools()]
    else:
        # Fallback inspection for MCPServer
        tools = list(getattr(mcp, "_tools", {}).keys())

    expected_tools = {
        "search_documents",
        "search_similar_documents",
        "add_or_update_documents",
        "delete_documents",
        "get_document",
        "get_documents",
        "create_index",
        "delete_index",
        "list_indexes",
        "get_index_settings",
        "update_index_settings",
    }
    assert expected_tools.issubset(set(tools))


@patch("mcp_with_meili.server.get_client")
def test_server_tool_execution(mock_get_client):
    mock_wrapper = MagicMock()
    mock_get_client.return_value = mock_wrapper
    mock_wrapper.search.return_value = {"hits": [], "estimatedTotalHits": 0}

    res = search_documents(index_name="documents", query="hello")

    assert res == {"hits": [], "estimatedTotalHits": 0}
    mock_wrapper.search.assert_called_once()
