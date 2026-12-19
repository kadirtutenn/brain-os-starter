"""Indexing and deterministic retrieval."""



def __getattr__(name: str):
    # Lazy: chunker imports runtime.retrieval.tokenize, and index imports the chunker.
    if name == "RetrievalIndex":
        from .index import RetrievalIndex
        return RetrievalIndex
    raise AttributeError(name)


__all__ = ["RetrievalIndex"]
