from unittest.mock import MagicMock

from meilisearch.errors import MeilisearchApiError

from mcp_with_meili.client import MeiliClientWrapper
from mcp_with_meili.schemas import HybridSearchOptions
from mcp_with_meili.tools import documents as doc_tools
from mcp_with_meili.tools import indexes as idx_tools
from mcp_with_meili.tools import search as search_tools


def test_search_documents(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_meili_client.index("documents").search.return_value = {
        "hits": [{"id": "1", "title": "Doc 1"}],
        "estimatedTotalHits": 1,
    }

    hybrid_opts = HybridSearchOptions(semanticRatio=0.7, embedder="default")
    res = search_tools.search_documents(
        client_wrapper=client_wrapper,
        index_name="documents",
        query="test query",
        limit=10,
        filter="category = 'news'",
        sort=["created_at:desc"],
        hybrid=hybrid_opts,
    )

    mock_meili_client.index("documents").search.assert_called_once_with(
        "test query",
        {
            "limit": 10,
            "offset": 0,
            "showRankingScore": True,
            "filter": "category = 'news'",
            "sort": ["created_at:desc"],
            "hybrid": {"semanticRatio": 0.7, "embedder": "default"},
        },
    )
    assert res["hits"][0]["id"] == "1"


def test_search_similar_documents(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_meili_client.http_requests.post.return_value = {
        "hits": [{"id": "2", "title": "Similar Doc"}],
    }

    res = search_tools.search_similar_documents(
        client_wrapper=client_wrapper,
        index_name="documents",
        id="1",
        embedder="default",
        limit=5,
    )

    mock_meili_client.http_requests.post.assert_called_once_with(
        "indexes/documents/similar",
        body={
            "id": "1",
            "limit": 5,
            "offset": 0,
            "showRankingScore": True,
            "embedder": "default",
        },
    )
    assert res["hits"][0]["id"] == "2"


def test_add_or_update_documents(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_task = MagicMock()
    mock_task.task_uid = 123
    mock_meili_client.index("documents").add_documents.return_value = mock_task

    docs = [{"id": "1", "title": "New Doc"}]
    res = doc_tools.add_or_update_documents(
        client_wrapper=client_wrapper,
        index_name="documents",
        documents=docs,
        primary_key="id",
    )

    mock_meili_client.index("documents").add_documents.assert_called_once_with(
        docs, primary_key="id"
    )
    assert res["task_uid"] == 123
    assert res["status"] == "enqueued"


def test_delete_documents(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_task = MagicMock()
    mock_task.task_uid = 456
    mock_meili_client.index("documents").delete_documents.return_value = mock_task

    res = doc_tools.delete_documents(
        client_wrapper=client_wrapper,
        index_name="documents",
        document_ids=["1", "2"],
    )

    mock_meili_client.index("documents").delete_documents.assert_called_once_with(["1", "2"])
    assert res["task_uid"] == 456


def test_get_document(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_meili_client.index("documents").get_document.return_value = {"id": "1", "title": "Test"}

    res = doc_tools.get_document(
        client_wrapper=client_wrapper,
        index_name="documents",
        document_id="1",
    )

    assert res["id"] == "1"


def test_create_and_delete_index(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_task = MagicMock()
    mock_task.task_uid = 789
    mock_meili_client.create_index.return_value = mock_task
    mock_meili_client.delete_index.return_value = mock_task

    create_res = idx_tools.create_index(
        client_wrapper=client_wrapper, index_name="new_index", primary_key="id"
    )
    assert create_res["task_uid"] == 789

    delete_res = idx_tools.delete_index(client_wrapper=client_wrapper, index_name="new_index")
    assert delete_res["task_uid"] == 789


def test_update_index_settings(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_task = MagicMock()
    mock_task.task_uid = 999
    mock_meili_client.index("documents").update_settings.return_value = mock_task

    embedders = {"default": {"source": "huggingFace", "model": "cl-nagoya/ruri-v3-30m"}}
    res = idx_tools.update_index_settings(
        client_wrapper=client_wrapper,
        index_name="documents",
        searchable_attributes=["title", "content"],
        embedders=embedders,
    )

    mock_meili_client.index("documents").update_settings.assert_called_once_with(
        {
            "searchableAttributes": ["title", "content"],
            "embedders": embedders,
        }
    )
    assert res["task_uid"] == 999


def test_client_error_handling(client_wrapper: MeiliClientWrapper, mock_meili_client: MagicMock):
    mock_response = MagicMock()
    mock_response.status_code = 404
    mock_response.text = '{"message": "Index not found", "code": "index_not_found"}'

    mock_meili_client.index("documents").search.side_effect = MeilisearchApiError(
        "Index not found",
        mock_response,
    )

    res = search_tools.search_documents(
        client_wrapper=client_wrapper,
        index_name="documents",
        query="test",
    )

    assert res["status"] == "error"
    assert "Meilisearch API error" in res["error"]
