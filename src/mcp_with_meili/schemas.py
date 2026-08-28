from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field


class HybridSearchOptions(BaseModel):
    """Configuration options for hybrid search combining keyword and vector search."""

    semanticRatio: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description=(
            "Weight given to semantic search relative to keyword search. "
            "0.0 means keyword search only, 1.0 means vector search only."
        ),
    )
    embedder: Optional[str] = Field(
        default=None,
        description="Name of the embedder defined in index settings to use.",
    )


class SearchRequest(BaseModel):
    """Parameters for searching documents in a Meilisearch index."""

    index_name: str = Field(description="The target Meilisearch index name (e.g., 'documents').")
    query: Optional[str] = Field(
        default=None,
        description="The search query text.",
    )
    limit: int = Field(
        default=20,
        ge=1,
        le=1000,
        description="Maximum number of documents to return.",
    )
    offset: int = Field(
        default=0,
        ge=0,
        description="Number of documents to skip for pagination.",
    )
    filter: Optional[Union[str, List[Union[str, List[str]]]]] = Field(
        default=None,
        description="Filter query (e.g., \"category = 'news' AND score > 0.5\").",
    )
    sort: Optional[List[str]] = Field(
        default=None,
        description='Attributes to sort by (e.g., ["created_at:desc"]).',
    )
    facets: Optional[List[str]] = Field(
        default=None,
        description="Facets to retrieve count distributions for.",
    )
    distinct: Optional[str] = Field(
        default=None,
        description="Attribute name to collapse results on (deduplication).",
    )
    showRankingScore: bool = Field(
        default=True,
        description="Whether to return ranking score detail for each hit.",
    )
    hybrid: Optional[HybridSearchOptions] = Field(
        default=None,
        description="Hybrid search settings combining semantic and full-text search.",
    )
    vector: Optional[List[float]] = Field(
        default=None,
        description="Custom query vector for vector search.",
    )
    attributesToRetrieve: Optional[List[str]] = Field(
        default=None,
        description="List of document attributes to retrieve. Defaults to all attributes '*'.",
    )


class SimilarSearchRequest(BaseModel):
    """Parameters for finding documents similar to a reference document."""

    index_name: str = Field(description="The target Meilisearch index name.")
    id: Union[str, int] = Field(description="The document ID to find similar documents for.")
    embedder: Optional[str] = Field(
        default=None,
        description="Name of the embedder defined in index settings.",
    )
    limit: int = Field(
        default=20,
        ge=1,
        le=1000,
        description="Maximum number of similar documents to return.",
    )
    offset: int = Field(
        default=0,
        ge=0,
        description="Number of documents to skip.",
    )
    filter: Optional[Union[str, List[Union[str, List[str]]]]] = Field(
        default=None,
        description="Filter query to refine similar document selection.",
    )
    showRankingScore: bool = Field(
        default=True,
        description="Whether to include ranking score details.",
    )
    attributesToRetrieve: Optional[List[str]] = Field(
        default=None,
        description="List of document attributes to retrieve.",
    )


class AddDocumentsRequest(BaseModel):
    """Request payload for adding or replacing documents in an index."""

    index_name: str = Field(description="The target Meilisearch index name.")
    documents: List[Dict[str, Any]] = Field(
        description="List of document dictionaries to insert or update.",
    )
    primary_key: Optional[str] = Field(
        default=None,
        description="Primary key field name for the index (e.g., 'id').",
    )


class DeleteDocumentsRequest(BaseModel):
    """Request payload for deleting documents by IDs from an index."""

    index_name: str = Field(description="The target Meilisearch index name.")
    document_ids: List[Union[str, int]] = Field(
        description="List of document IDs to delete.",
    )


class CreateIndexRequest(BaseModel):
    """Request payload for creating a new Meilisearch index."""

    index_name: str = Field(description="Name of the index to create.")
    primary_key: Optional[str] = Field(
        default=None,
        description="Optional primary key field name (e.g., 'id').",
    )


class EmbedderConfig(BaseModel):
    """Embedder configuration for vector search in Meilisearch v1.10+."""

    source: str = Field(
        default="openAi",
        description="Source of embeddings (e.g., 'openAi', 'huggingFace', 'ollama', 'rest').",
    )
    model: Optional[str] = Field(
        default=None,
        description="Model name/identifier (e.g., 'cl-nagoya/ruri-v3-30m').",
    )
    apiKey: Optional[str] = Field(
        default=None,
        description="API Key if required by embedding provider.",
    )
    dimensions: Optional[int] = Field(
        default=None,
        description="Dimensions of the vector embeddings.",
    )
    url: Optional[str] = Field(
        default=None,
        description="Endpoint URL for REST or local embedder services.",
    )
    documentTemplate: Optional[str] = Field(
        default=None,
        description="Liquid template string for formatting documents.",
    )


class IndexSettingsRequest(BaseModel):
    """Request payload for updating index settings."""

    index_name: str = Field(description="The target Meilisearch index name.")
    searchableAttributes: Optional[List[str]] = Field(
        default=None,
        description="Fields searchable by keyword.",
    )
    filterableAttributes: Optional[List[str]] = Field(
        default=None,
        description="Fields usable in filters and facets.",
    )
    sortableAttributes: Optional[List[str]] = Field(
        default=None,
        description="Fields usable in sort ordering.",
    )
    rankingRules: Optional[List[str]] = Field(
        default=None,
        description="Ordered list of ranking rules.",
    )
    distinctAttribute: Optional[str] = Field(
        default=None,
        description="Attribute used for deduplicating search results.",
    )
    localizedAttributes: Optional[List[Dict[str, Any]]] = Field(
        default=None,
        description="Localized attributes settings (e.g., for Japanese tokenization).",
    )
    embedders: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Dictionary mapping embedder names to embedder configuration dictionaries.",
    )
