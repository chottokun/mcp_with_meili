from typing import Any, Dict, List, Optional, Union

from mcp_with_meili.client import MeiliClientWrapper


def add_or_update_documents(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
    documents: List[Dict[str, Any]],
    primary_key: Optional[str] = None,
) -> Dict[str, Any]:
    """Add new documents or update existing documents in a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the Meilisearch index.
        documents: List of document objects to add or update.
        primary_key: Optional primary key field name.

    Returns:
        Dict containing task status and task_uid.
    """
    return client_wrapper.add_documents(
        index_name=index_name, documents=documents, primary_key=primary_key
    )


def delete_documents(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
    document_ids: List[Union[str, int]],
) -> Dict[str, Any]:
    """Delete documents by their IDs from a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the Meilisearch index.
        document_ids: List of document IDs to delete.

    Returns:
        Dict containing task status and task_uid.
    """
    return client_wrapper.delete_documents(index_name=index_name, document_ids=document_ids)


def get_document(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
    document_id: Union[str, int],
) -> Dict[str, Any]:
    """Fetch a single document by ID from a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the Meilisearch index.
        document_id: ID of the document to retrieve.

    Returns:
        Document dict or error info.
    """
    return client_wrapper.get_document(index_name=index_name, document_id=document_id)


def get_documents(
    client_wrapper: MeiliClientWrapper,
    index_name: str,
    limit: int = 20,
    offset: int = 0,
    fields: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Fetch documents with pagination from a Meilisearch index.

    Args:
        client_wrapper: MeiliClientWrapper instance.
        index_name: Name of the Meilisearch index.
        limit: Number of documents to return.
        offset: Number of documents to skip.
        fields: Specific document fields to retrieve.

    Returns:
        List of documents or error info.
    """
    return client_wrapper.get_documents(
        index_name=index_name, limit=limit, offset=offset, fields=fields
    )
