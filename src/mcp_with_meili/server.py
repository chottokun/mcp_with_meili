from typing import Any, Dict, List, Optional, Union

from dotenv import load_dotenv

try:
    from mcp.server.mcpserver import MCPServer

    mcp = MCPServer("mcp-with-meili")
except ImportError:
    from mcp.server.fastmcp import FastMCP  # type: ignore[attr-defined]

    mcp = FastMCP("mcp-with-meili")

from mcp_with_meili.client import MeiliClientWrapper
from mcp_with_meili.tools import documents as doc_tools
from mcp_with_meili.tools import indexes as idx_tools
from mcp_with_meili.tools import search as search_tools

load_dotenv()

_client_wrapper: Optional[MeiliClientWrapper] = None


def get_client() -> MeiliClientWrapper:
    """Lazy initialization of MeiliClientWrapper."""
    global _client_wrapper
    if _client_wrapper is None:
        _client_wrapper = MeiliClientWrapper()
    return _client_wrapper


# --- Search Tools ---


@mcp.tool()
def search_documents(
    index_name: str,
    query: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
    filter: Optional[Union[str, List[Union[str, List[str]]]]] = None,
    sort: Optional[List[str]] = None,
    facets: Optional[List[str]] = None,
    distinct: Optional[str] = None,
    show_ranking_score: bool = True,
    hybrid: Optional[Dict[str, Any]] = None,
    vector: Optional[List[float]] = None,
    attributes_to_retrieve: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Execute full-text, vector, or hybrid search on a Meilisearch index.

    Supports advanced filtering, sorting, facets, distinct deduplication, and hybrid vector search.

    Args:
        index_name: The target Meilisearch index name (e.g. 'documents').
        query: The search query string.
        limit: Max number of search results to return (default: 20).
        offset: Number of search results to skip for pagination.
        filter: Filter expression (e.g. "category = 'tech' AND price > 10").
        sort: Attributes to sort search results by (e.g. ["created_at:desc"]).
        facets: List of facet attribute names to calculate hit counts for.
        distinct: Attribute name to collapse/deduplicate search results on.
        show_ranking_score: Return details of ranking score per hit.
        hybrid: Hybrid search options dict (e.g. {'semanticRatio': 0.5, 'embedder': 'default'}).
        vector: Custom vector float array for vector search.
        attributes_to_retrieve: List of document attributes to include in response.
    """
    client = get_client()
    return search_tools.search_documents(
        client_wrapper=client,
        index_name=index_name,
        query=query,
        limit=limit,
        offset=offset,
        filter=filter,
        sort=sort,
        facets=facets,
        distinct=distinct,
        show_ranking_score=show_ranking_score,
        hybrid=hybrid,
        vector=vector,
        attributes_to_retrieve=attributes_to_retrieve,
    )


@mcp.tool()
def search_similar_documents(
    index_name: str,
    id: Union[str, int],
    embedder: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
    filter: Optional[Union[str, List[Union[str, List[str]]]]] = None,
    show_ranking_score: bool = True,
    attributes_to_retrieve: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Find documents similar to a target document using Meilisearch vector similarity API.

    Args:
        index_name: Target Meilisearch index name.
        id: Document ID to find similar documents for.
        embedder: Name of embedder specified in index settings.
        limit: Max number of similar documents to return.
        offset: Pagination offset.
        filter: Filter expression to restrict similar candidates.
        show_ranking_score: Include ranking score details.
        attributes_to_retrieve: List of attributes to retrieve.
    """
    client = get_client()
    return search_tools.search_similar_documents(
        client_wrapper=client,
        index_name=index_name,
        id=id,
        embedder=embedder,
        limit=limit,
        offset=offset,
        filter=filter,
        show_ranking_score=show_ranking_score,
        attributes_to_retrieve=attributes_to_retrieve,
    )


# --- Document Tools ---


@mcp.tool()
def add_or_update_documents(
    index_name: str,
    documents: List[Dict[str, Any]],
    primary_key: Optional[str] = None,
) -> Dict[str, Any]:
    """Add new documents or update existing documents in a Meilisearch index.

    Args:
        index_name: Target index name.
        documents: List of document dicts to add or update.
        primary_key: Optional primary key field name.
    """
    client = get_client()
    return doc_tools.add_or_update_documents(
        client_wrapper=client,
        index_name=index_name,
        documents=documents,
        primary_key=primary_key,
    )


@mcp.tool()
def delete_documents(
    index_name: str,
    document_ids: List[Union[str, int]],
) -> Dict[str, Any]:
    """Delete documents by ID from a Meilisearch index.

    Args:
        index_name: Target index name.
        document_ids: List of document IDs to delete.
    """
    client = get_client()
    return doc_tools.delete_documents(
        client_wrapper=client, index_name=index_name, document_ids=document_ids
    )


@mcp.tool()
def get_document(
    index_name: str,
    document_id: Union[str, int],
) -> Dict[str, Any]:
    """Fetch a single document by ID from a Meilisearch index.

    Args:
        index_name: Target index name.
        document_id: Document ID to fetch.
    """
    client = get_client()
    return doc_tools.get_document(
        client_wrapper=client, index_name=index_name, document_id=document_id
    )


@mcp.tool()
def get_documents(
    index_name: str,
    limit: int = 20,
    offset: int = 0,
    fields: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Fetch documents with pagination from a Meilisearch index.

    Args:
        index_name: Target index name.
        limit: Max number of documents to return.
        offset: Pagination offset.
        fields: Specific document fields to retrieve.
    """
    client = get_client()
    return doc_tools.get_documents(
        client_wrapper=client,
        index_name=index_name,
        limit=limit,
        offset=offset,
        fields=fields,
    )


# --- Index Management Tools ---


@mcp.tool()
def create_index(
    index_name: str,
    primary_key: Optional[str] = None,
) -> Dict[str, Any]:
    """Create a new Meilisearch index.

    Args:
        index_name: Name of the index to create.
        primary_key: Primary key field name.
    """
    client = get_client()
    return idx_tools.create_index(
        client_wrapper=client, index_name=index_name, primary_key=primary_key
    )


@mcp.tool()
def delete_index(
    index_name: str,
) -> Dict[str, Any]:
    """Delete a Meilisearch index.

    Args:
        index_name: Target index name.
    """
    client = get_client()
    return idx_tools.delete_index(client_wrapper=client, index_name=index_name)


@mcp.tool()
def list_indexes() -> Dict[str, Any]:
    """List all Meilisearch indexes."""
    client = get_client()
    return idx_tools.list_indexes(client_wrapper=client)


@mcp.tool()
def get_index_settings(
    index_name: str,
) -> Dict[str, Any]:
    """Get settings for a Meilisearch index.

    Args:
        index_name: Target index name.
    """
    client = get_client()
    return idx_tools.get_index_settings(client_wrapper=client, index_name=index_name)


@mcp.tool()
def update_index_settings(
    index_name: str,
    searchable_attributes: Optional[List[str]] = None,
    filterable_attributes: Optional[List[str]] = None,
    sortable_attributes: Optional[List[str]] = None,
    ranking_rules: Optional[List[str]] = None,
    distinct_attribute: Optional[str] = None,
    localized_attributes: Optional[List[Dict[str, Any]]] = None,
    embedders: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Update settings for a Meilisearch index, including vector embedder configurations.

    Args:
        index_name: Target index name.
        searchable_attributes: List of searchable attribute names.
        filterable_attributes: List of filterable attribute names.
        sortable_attributes: List of sortable attribute names.
        ranking_rules: List of ranking rules.
        distinct_attribute: Distinct attribute for deduplication.
        localized_attributes: Localized attributes settings.
        embedders: Embedder dictionary settings for vector search.
    """
    client = get_client()
    return idx_tools.update_index_settings(
        client_wrapper=client,
        index_name=index_name,
        searchable_attributes=searchable_attributes,
        filterable_attributes=filterable_attributes,
        sortable_attributes=sortable_attributes,
        ranking_rules=ranking_rules,
        distinct_attribute=distinct_attribute,
        localized_attributes=localized_attributes,
        embedders=embedders,
    )


def main() -> None:
    """Entry point for mcp-with-meili CLI server."""
    mcp.run()


if __name__ == "__main__":
    main()
