# Lesson 18 — AI and LLM integration

An LLM generates text from a prompt and context. Understand the app flow before connecting a provider.

Flow: collect input → validate → prepare prompt → call a model service → handle loading/errors → display output for user review.

Never commit API keys; use environment variables or Streamlit secrets. Model output can be wrong and should be checked.

CareerPilot connection: keep model calls in service modules, separate from UI code. User approval should remain explicit before external actions.