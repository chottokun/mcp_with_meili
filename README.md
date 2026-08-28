# mcp_with_meili

最新の Model Context Protocol (MCP) 仕様および最新 Meilisearch 機能をフル活用した、日本語・RAG・ハイブリッド検索対応のモダンな MCP サーバーパッケージです。

LLM（Claude Desktop、LibreChat、Cursor 等）から Meilisearch の高度な検索 API やインデックス/ドキュメント操作をシームレスに利用できます。

---

## ✨ 主な機能

- **最新 MCP (FastMCP) 仕様準拠**: LLM が的確に判定できる詳細な docstring と Pydantic (v2) による型安全なツール定義。
- **Meilisearch v1.10+ 最新検索機能の完全サポート**:
  - **ハイブリッド検索 / ベクトル検索**: `hybrid`（`semanticRatio`, `embedder`）、`vector` クエリをサポート。
  - **高度な検索パラメータ**: `filter`, `sort`, `facets`, `distinct`, `showRankingScore` などの完全サポート。
  - **類似ドキュメント検索**: `similar` API をサポート。
- **インデックス & ドキュメント操作**:
  - ドキュメントの追加・更新・削除・個別/一括取得。
  - インデックス作成・削除・一覧表示および Embedder（`ruri-v3-30m` や OpenAI 等）の設定更新。
- **信頼性の高いエラーハンドリング**: Meilisearch の API エラーや接続エラーをキャッチし、MCP エラーとして分かりやすく構造化して返却。
- **オフライン完結ユニットテスト**: モックを使用した高速な CI/CD テスト基盤。

---

## 🛠️ MCP ツール一覧

| ツール名 | 説明 |
| :--- | :--- |
| `search_documents` | 全文検索・ベクトル検索・ハイブリッド検索（フィルター、ソート、ファセット、Distinct表示対応）を実行 |
| `search_similar_documents` | 対象ドキュメント ID と類似するドキュメントを Meilisearch Vector Similarity API で検索 |
| `add_or_update_documents` | インデックスへのドキュメント追加・更新（アップサート） |
| `delete_documents` | 指定した ID リストのドキュメントを削除 |
| `get_document` | 単一ドキュメントを ID で取得 |
| `get_documents` | ページネーション付きでドキュメント一覧を取得 |
| `create_index` | 新しい Meilisearch インデックスを作成 |
| `delete_index` | インデックスを削除 |
| `list_indexes` | 全インデックスの一覧を取得 |
| `get_index_settings` | インデックスの設定情報を取得 |
| `update_index_settings` | 検索対象属性、フィルター設定、および Embedder（ベクトル設定）等を更新 |

---

## ⚙️ 環境変数設定

以下の環境変数を設定または `.env` ファイルに記述してください。

```env
MEILISEARCH_URL=http://localhost:7700  # Meilisearch サーバーの URL
MEILI_MASTER_KEY=your_master_key      # Meilisearch API マスターキー
```

---

## 💻 MCP クライアント設定例

### 1. Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "meilisearch": {
      "command": "python",
      "args": [
        "-m",
        "mcp_with_meili.server"
      ],
      "env": {
        "MEILISEARCH_URL": "http://localhost:7700",
        "MEILI_MASTER_KEY": "your_master_key"
      }
    }
  }
}
```

### 2. Docker Compose での起動

```bash
docker compose up --build -d
```

---

## 🧪 開発・テスト手順

### 1. 依存関係のインストール

```bash
pip install -e ".[dev]"
```

### 2. Lint & フォーマットチェック (`ruff`)

```bash
ruff check .
ruff format --check .
```

### 3. 型チェック (`mypy`)

```bash
mypy src
```

### 4. ユニットテスト実行 (`pytest`)

```bash
python -m pytest tests/test_tools.py tests/test_server.py
```
