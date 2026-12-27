# IDEA MATRIX Engine 2 — Reference Matching

Hybrid discovery: user-provided references are analysed first, then additional references are discovered when useful. Engine 2 analyses references and matches them to Engine 1 shot/sequence needs. It does not edit timelines.

## Foundation scope
Provider-independent contracts, orchestration, scoring, source validation, JSON export and tests. External search, media decoding, vision inference, cloud processing and Resolve connectivity are future adapters, not yet implemented.

## Extension points
Implement DiscoveryProvider, ReferenceAnalyzer or StorageProvider protocols and register them in ProviderRegistry. Provider-specific dependencies stay outside core.

## Safety
Respect access controls and platform terms. Licensing defaults to unknown; public accessibility is not reuse permission. Cloud upload is disabled by default. Never invent sources, timestamps or observations.

Run: python -m pip install -e ".[test]" && pytest
