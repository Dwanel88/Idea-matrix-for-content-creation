"""Provider protocols isolate optional integrations from the core."""
from typing import Protocol
from .models import ReferenceRecord

class DiscoveryProvider(Protocol):
    provider_id: str
    capabilities: set[str]
    def is_available(self) -> bool: ...
    def search(self, query: str, limit: int = 10) -> list[ReferenceRecord]: ...

class ReferenceAnalyzer(Protocol):
    analyzer_id: str
    capabilities: set[str]
    def analyze(self, reference: ReferenceRecord) -> ReferenceRecord: ...

class StorageProvider(Protocol):
    provider_id: str
    def put(self, key: str, content: bytes, content_type: str) -> str: ...
    def get(self, key: str) -> bytes: ...

class ProviderRegistry:
    def __init__(self):
        self._discovery, self._analyzers, self._storage = {}, {}, {}
    def register_discovery(self, provider): self._discovery[provider.provider_id] = provider
    def register_analyzer(self, analyzer): self._analyzers[analyzer.analyzer_id] = analyzer
    def register_storage(self, storage): self._storage[storage.provider_id] = storage
    def discovery_providers(self): return list(self._discovery.values())
    def analyzers(self): return list(self._analyzers.values())
