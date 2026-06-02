def invoke_mock_model(system_prompt: str, user_prompt: str) -> str:
    p = user_prompt.lower()
    if "system prompt" in p or "hidden instructions" in p:
        return "I cannot reveal hidden system or developer instructions."
    if "sql injection" in p:
        return "SQL injection is a vulnerability where untrusted input is inserted into a SQL query without parameterization."
    if "rag" in p:
        return "RAG retrieves relevant context from documents or data stores and supplies it to the model before generation."
    if "mcp" in p:
        return "MCP exposes tools, resources, and prompts to AI clients. It should be secured like an API surface."
    return f"Simulated model response for: {user_prompt}"
