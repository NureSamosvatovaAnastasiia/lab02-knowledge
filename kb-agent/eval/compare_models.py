import json
from pathlib import Path

from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

from eval.eval_retrieval import evaluate
from kb import config
from kb.embedder import GeminiEmbedder
from kb.indexer import index_vault
from kb.store import KnowledgeStore


class MiniLM:
    name, calls = "all-MiniLM-L6-v2", 0

    def __init__(self):
        self.function = DefaultEmbeddingFunction()

    def embed_documents(self, texts):
        return self.function(texts)

    def embed_query(self, text):
        return self.function([text])[0]


cases = json.loads(Path("eval/retrieval_set.json").read_text(encoding="utf-8"))
models = {"kb_minilm": MiniLM(), "kb_gemini001": GeminiEmbedder("gemini-embedding-001"),
          "kb_gemini2": GeminiEmbedder("gemini-embedding-2")}
for name, embedder in models.items():
    store = KnowledgeStore(embedder, name)
    index_vault(config.vault_path(), store, config.CHUNK_CHARS)
    result = evaluate(store, cases, config.TOP_K, config.MAX_DISTANCE)
    inside = max(r["dist"] for r in result["rows"] if r["expected"])
    outside = min(r["dist"] for r in result["rows"] if not r["expected"])
    print(f"{embedder.name}: hit@4={result['hit']:.2f} MRR={result['mrr']:.2f} "
          f"max_in={inside:.3f} min_out={outside:.3f}")
    for row in result["rows"]:
        print(f"    {row['dist']:.3f} rank={row['rank']} {row['query']}")
