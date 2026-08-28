from typing import Any, Dict, List, Optional

from mcp_with_meili.client import MeiliClientWrapper


def create_index(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
    primary_key: Optional[str] = None,
) -> Dict[str, Any]:
    """Create a new Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the index to create.
        primary_key: Optional primary key field name.

    Returns:
        Dict with task status and task_uid.
    """
    return client_wrapper.create_index(index_name=index_name, primary_key=primary_key)


def delete_index(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
) -> Dict[str, Any]:
    """Delete a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the index to delete.

    Returns:
        Dict with task status and task_uid.
    """
    return client_wrapper.delete_index(index_name=index_name)


def list_indexes(
    client_wrapper: MeiliClientWrapper,
) -> Dict[str, Any]:
    """List all Meilisearch indexes.

    Args:
        client_wrapper: MeiliClientWrapper instance.

    Returns:
        Dict containing list of indexes.
    """
    return client_wrapper.list_indexes()


def get_index_settings(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
) -> Dict[str, Any]:
    """Retrieve settings for a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the index.

    Returns:
        Dict containing index settings or error info.
    """
    return client_wrapper.get_index_settings(index_name=index_name)


def update_index_settings(
    client_wrapper: MeiliClientWrapper,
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
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the Meilisearch index.
        searchable_attributes: Fields searchable by keyword.
        filterable_attributes: Fields usable in filters and facets.
        sortable_attributes: Fields usable in sort rules.
        ranking_rules: Ordered list of ranking rules.
        distinct_attribute: Deduplication attribute.
        localized_attributes: Localized attributes (e.g., Japanese tokenization settings).
        embedders: Dictionary mapping embedder names to configurations.

    Returns:
        Dict with task status and task_uid.
    """
    settings: Dict[str, Any] = {}
    if searchable_attributes is not None:
        settings["searchableAttributes"] = searchable_attributes
    if filterable_attributes is not None:
        settings["filterableAttributes"] = filterable_attributes
    if sortable_attributes is not None:
        settings["sortableAttributes"] = sortable_attributes
    if ranking_rules is not None:
        settings["rankingRules"] = ranking_rules
    if distinct_attribute is not None:
        settings["distinctAttribute"] = distinct_attribute
    if localized_attributes is not None:
        settings["localizedAttributes"] = localized_attributes
    if embedders is not None:
        settings["embedders"] = embedders

    return client_wrapper.update_index_settings(index_name=index_name, settings=settings)
