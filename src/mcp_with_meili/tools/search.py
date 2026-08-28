from typing import Any, Dict, List, Optional, Union

from mcp_with_meili.client import MeiliClientWrapper
from mcp_with_meili.schemas import HybridSearchOptions


def search_documents(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
    query: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
    filter: Optional[Union[str, List[Union[str, List[str]]]]] = None,
    sort: Optional[List[str]] = None,
    facets: Optional[List[str]] = None,
    distinct: Optional[str] = None,
    show_ranking_score: bool = True,
    hybrid: Optional[Union[HybridSearchOptions, Dict[str, Any]]] = None,
    vector: Optional[List[float]] = None,
    attributes_to_retrieve: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Execute full-text, vector, or hybrid search on a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the Meilisearch index.
        query: Search query text.
        limit: Max number of documents to return (default 20).
        offset: Pagination offset.
        filter: Filter expression (e.g. "category = 'tech' AND year > 2022").
        sort: List of sort rules (e.g. ["date:desc"]).
        facets: List of facet attributes to calculate distributions for.
        distinct: Attribute name to collapse results on.
        show_ranking_score: Return details of ranking score per hit.
        hybrid: Hybrid search options (dict or HybridSearchOptions model).
        vector: Custom query vector floats.
        attributes_to_retrieve: List of document attributes to include in response.

    Returns:
        Dict containing search hits, query parameters, total count, facets, or error info.
    """
    search_params: Dict[str, Any] = {
        "limit": limit,
        "offset": offset,
        "showRankingScore": show_ranking_score,
    }

    if filter is not None:
        search_params["filter"] = filter
    if sort is not None:
        search_params["sort"] = sort
    if facets is not None:
        search_params["facets"] = facets
    if distinct is not None:
        search_params["distinct"] = distinct
    if vector is not None:
        search_params["vector"] = vector
    if attributes_to_retrieve is not None:
        search_params["attributesToRetrieve"] = attributes_to_retrieve

    if hybrid is not None:
        if isinstance(hybrid, HybridSearchOptions):
            hybrid_dict = hybrid.model_dump(exclude_none=True)
        elif isinstance(hybrid, dict):
            hybrid_dict = hybrid
        else:
            hybrid_dict = {}
        search_params["hybrid"] = hybrid_dict

    return client_wrapper.search(index_name=index_name, query=query, search_params=search_params)


def search_similar_documents(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
    id: Union[str, int],
    embedder: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
    filter: Optional[Union[str, List[Union[str, List[str]]]]] = None,
    show_ranking_score: bool = True,
    attributes_to_retrieve: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Find documents similar to a reference document in a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the target Meilisearch index.
        id: ID of the document to find similar documents for.
        embedder: Name of the embedder defined in index settings.
        limit: Max number of similar documents to return.
        offset: Pagination offset.
        filter: Filter expression to refine search.
        show_ranking_score: Return ranking score details.
        attributes_to_retrieve: List of document attributes to retrieve.

    Returns:
        Dict containing similar document hits or error info.
    """
    similar_params: Dict[str, Any] = {
        "id": id,
        "limit": limit,
        "offset": offset,
        "showRankingScore": show_ranking_score,
    }

    if embedder is not None:
        similar_params["embedder"] = embedder
    if filter is not None:
        similar_params["filter"] = filter
    if attributes_to_retrieve is not None:
        similar_params["attributesToRetrieve"] = attributes_to_retrieve

    return client_wrapper.search_similar(index_name=index_name, similar_params=similar_params)
