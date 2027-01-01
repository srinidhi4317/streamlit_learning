# Lesson 17 — APIs and external services

An API lets software systems communicate. This example sends an HTTP GET request and parses the JSON response.

Key ideas: requests.get sends the request; always set a timeout; raise_for_status detects unsuccessful responses; response.json parses JSON into Python objects.

Practice: try different IDs, handle a 404, and move the request into a function. Store secret keys in environment variables or Streamlit secrets, never in Git.

CareerPilot connection: job APIs can fail or respond slowly, so handle timeouts, rate limits, and invalid responses.