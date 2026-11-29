workspace "AgenticAI Architecture" "Generative AI + Multi-Agent Systems" {
    model {
        user = person "User" "Uses the AgenticAI platform across domain-specific apps."

        llm = softwareSystem "LLM Providers" "OpenAI, Azure OpenAI, Google Gemini, Groq, and other model providers."
        externalData = softwareSystem "External Data Services" "Weather, flights, hotel, market, news, and sports data sources."
        knowledgeStore = softwareSystem "Vector Stores / Session State" "ChromaDB, session memory, and retrieval-backed context stores."

        platform = softwareSystem "AgenticAI Platform" "A multi-agent GenAI platform composed of specialized domain apps." {
            odyssey = container "Odyssey" "OpenAI Agents SDK" "Travel planning assistant"
            remedy = container "Remedy" "LangChain + Retrieval" "Healthcare information assistant with grounded retrieval"
            nexus = container "Nexus" "OpenAI Agents SDK" "Research orchestrator and specialist assistant"
            athena = container "Athena" "LangGraph" "Deep research and synthesis workflow"
            fifa = container "Fifa" "LangGraph + MCP" "World Cup data and scoring dashboard"
        }

        user -> platform "Uses"
        platform -> llm "Calls model endpoints"
        platform -> externalData "Reads weather, flight, hotel, market, and news data"
        platform -> knowledgeStore "Persists conversation state and retrieval data"
        odyssey -> externalData "Searches travel APIs"
        remedy -> knowledgeStore "Retrieves grounded knowledge"
        nexus -> externalData "Queries market and news feeds"
        athena -> externalData "Collects research sources"
        fifa -> externalData "Fetches live match data"
    }

    views {
        systemContext platform "SystemContext" {
            include *
            autoLayout lr
        }
        theme default
    }
}
