# Lesson 19 — Caching, performance and deployment

Streamlit reruns scripts after interactions. The cache_data decorator stores data-producing function results; ttl controls expiry. cache_resource is intended for shared resources such as models or connection pools, with lifecycle and thread-safety considerations.

Deployment checklist: include requirements, configure secrets on the host, verify file/database persistence, test from a clean environment, and never commit private data or keys.

Practice: remove the cache decorator to compare, change TTL, and explore cache clearing.

CareerPilot connection: caching can reduce repeated job-feed calls, but user-specific data must never leak through a poorly designed cache key.