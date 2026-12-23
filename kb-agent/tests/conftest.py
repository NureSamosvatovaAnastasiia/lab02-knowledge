import shutil
from pathlib import Path

import chromadb
import pytest

from kb.embedder import HashEmbedder
from kb.indexer import index_vault
from kb.store import KnowledgeStore
from kb.tools import KnowledgeTools


@pytest.fixture
def vault(tmp_path):
    return Path(shutil.copytree(Path(__file__).parent / "vault", tmp_path / "vault"))


@pytest.fixture
def store(tmp_path):
    client = chromadb.PersistentClient(path=str(tmp_path / "chroma"))
    return KnowledgeStore(HashEmbedder(), "test_kb", client=client)


@pytest.fixture
def tools(vault, store):
    index_vault(vault, store)
    return KnowledgeTools(vault, store, max_distance=2.0)
