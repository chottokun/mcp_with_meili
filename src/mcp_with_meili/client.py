import os
from typing import Any, Dict, List, Optional

import meilisearch
from meilisearch.errors import (
    MeilisearchApiError,
    MeilisearchCommunicationError,
    MeilisearchTimeoutError,
)


class MeiliClientWrapper:
    """Wrapper around meilisearch.Client with error handling and helper methods."""

    def __init__(self, url: Optional[str] = None, api_key: Optional[str] = None) -> None:
        self.url: str = url or os.getenv("MEILISEARCH_URL") or "http://localhost:7700"
        self.api_key: Optional[str] = (
            api_key or os.getenv("MEILI_MASTER_KEY") or os.getenv("MEILISEARCH_API_KEY")
        )
        self._client = meilisearch.Client(url=self.url, api_key=self.api_key)

    @property
    def client(self) -> meilisearch.Client:
        return self._client

    def search(
        self, index_name: str, query: Optional[str], search_params: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Perform search on an index with error handling."""
        try:
            res: Dict[str, Any] = self._client.index(index_name).search(query, search_params)
            return res
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error during search: {str(err)}", "status": "error"}

    def search_similar(self, index_name: str, similar_params: Dict[str, Any]) -> Dict[str, Any]:
        """Perform similar document search on an index using raw HTTP POST request."""
        try:
            path = f"indexes/{index_name}/similar"
            http_req = getattr(self._client, "http_requests")
            res: Dict[str, Any] = http_req.post(path, body=similar_params)
            return res
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error: {str(err)}", "status": "error"}

    def add_documents(
        self, index_name: str, documents: List[Dict[str, Any]], primary_key: Optional[str] = None
    ) -> Dict[str, Any]:
        """Add or update documents in an index."""
        try:
            task = self._client.index(index_name).add_documents(documents, primary_key=primary_key)
            return {"task_uid": getattr(task, "task_uid", task), "status": "enqueued"}
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error adding documents: {str(err)}", "status": "error"}

    def delete_documents(self, index_name: str, document_ids: List[Any]) -> Dict[str, Any]:
        """Delete documents by ID from an index."""
        try:
            task = self._client.index(index_name).delete_documents(document_ids)
            return {"task_uid": getattr(task, "task_uid", task), "status": "enqueued"}
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error deleting documents: {str(err)}", "status": "error"}

    def get_document(self, index_name: str, document_id: Any) -> Dict[str, Any]:
        """Get a single document by ID from an index."""
        try:
            doc = self._client.index(index_name).get_document(document_id)
            return doc if isinstance(doc, dict) else dict(doc)
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error getting document: {str(err)}", "status": "error"}

    def get_documents(
        self, index_name: str, limit: int = 20, offset: int = 0, fields: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Get documents with pagination from an index."""
        try:
            params: Dict[str, Any] = {"limit": limit, "offset": offset}
            if fields:
                params["fields"] = fields
            res = self._client.index(index_name).get_documents(params)
            return res if isinstance(res, dict) else {"results": res}
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error getting documents: {str(err)}", "status": "error"}

    def create_index(self, index_name: str, primary_key: Optional[str] = None) -> Dict[str, Any]:
        """Create a new index."""
        try:
            options = {"primaryKey": primary_key} if primary_key else None
            task = self._client.create_index(index_name, options)
            return {"task_uid": getattr(task, "task_uid", task), "status": "enqueued"}
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error creating index: {str(err)}", "status": "error"}

    def delete_index(self, index_name: str) -> Dict[str, Any]:
        """Delete an index."""
        try:
            task = self._client.delete_index(index_name)
            return {"task_uid": getattr(task, "task_uid", task), "status": "enqueued"}
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error deleting index: {str(err)}", "status": "error"}

    def list_indexes(self) -> Dict[str, Any]:
        """List all indexes."""
        try:
            indexes = self._client.get_indexes()
            results = []
            for idx in indexes.get("results", []) if isinstance(indexes, dict) else indexes:
                if hasattr(idx, "uid"):
                    results.append({"uid": idx.uid, "primaryKey": idx.primary_key})
                elif isinstance(idx, dict):
                    results.append(idx)
            return {"indexes": results}
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {"error": f"Unexpected error listing indexes: {str(err)}", "status": "error"}

    def get_index_settings(self, index_name: str) -> Dict[str, Any]:
        """Get settings for an index."""
        try:
            settings = self._client.index(index_name).get_settings()
            return settings if isinstance(settings, dict) else dict(settings)
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {
                "error": f"Unexpected error getting index settings: {str(err)}",
                "status": "error",
            }

    def update_index_settings(self, index_name: str, settings: Dict[str, Any]) -> Dict[str, Any]:
        """Update settings for an index."""
        try:
            task = self._client.index(index_name).update_settings(settings)
            return {"task_uid": getattr(task, "task_uid", task), "status": "enqueued"}
        except MeilisearchApiError as err:
            return {
                "error": f"Meilisearch API error: {err.message} (code: {err.code})",
                "status": "error",
            }
        except (MeilisearchCommunicationError, MeilisearchTimeoutError) as err:
            return {"error": f"Meilisearch connection error: {str(err)}", "status": "error"}
        except Exception as err:
            return {
                "error": f"Unexpected error updating index settings: {str(err)}",
                "status": "error",
            }
