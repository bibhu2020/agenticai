workspace "AgenticAI Architecture" "Generative AI + Multi-Agent Systems" {
    model {
        user = person "User" "Uses the AgenticAI platform across domain-specific apps."

        llm = softwareSystem "LLM Providers" "OpenAI, Azure OpenAI, Google Gemini, Groq, and other model providers."
        externalData = softwareSystem "External Data Services" "Weather, flights, hotel, market, news, and sports data sources."
        knowledgeStore = softwareSystem "Vector Stores / Session State" "ChromaDB, session memory, and retrieval-backed context stores."

        platform = softwareSystem "AgenticAI Platform" "A multi-agent GenAI platform composed of specialized domain apps." {
            odyssey = container "Odyssey" "OpenAI Agents SDK" "Travel planning assistant" {
                odysseyPerception = component "Perception" "Input normalization and intent extraction" "LLM prompt layer"
                odysseyCognition = component "Cognition" "Reasoning, planning, and tool selection" "LLM orchestration"
                odysseyAction = component "Action" "Tool execution and external service integration" "APIs / MCP / retrieval"
                odysseyMemory = component "Memory" "Session state and knowledge persistence" "Vector stores / state management"
            }

            remedy = container "Remedy" "LangChain + Retrieval" "Healthcare information assistant with grounded retrieval" {
                remedyPerception = component "Perception" "Input normalization and intent extraction" "LLM prompt layer"
                remedyCognition = component "Cognition" "Reasoning, planning, and tool selection" "LLM orchestration"
                remedyAction = component "Action" "Tool execution and external service integration" "APIs / MCP / retrieval"
                remedyMemory = component "Memory" "Session state and knowledge persistence" "Vector stores / state management"
            }

            nexus = container "Nexus" "OpenAI Agents SDK" "Research orchestrator and specialist assistant" {
                nexusPerception = component "Perception" "Input normalization and intent extraction" "LLM prompt layer"
                nexusCognition = component "Cognition" "Reasoning, planning, and tool selection" "LLM orchestration"
                nexusAction = component "Action" "Tool execution and external service integration" "APIs / MCP / retrieval"
                nexusMemory = component "Memory" "Session state and knowledge persistence" "Vector stores / state management"
            }

            athena = container "Athena" "LangGraph" "Deep research and synthesis workflow" {
                athenaPerception = component "Perception" "Input normalization and intent extraction" "LLM prompt layer"
                athenaCognition = component "Cognition" "Reasoning, planning, and tool selection" "LLM orchestration"
                athenaAction = component "Action" "Tool execution and external service integration" "APIs / MCP / retrieval"
                athenaMemory = component "Memory" "Session state and knowledge persistence" "Vector stores / state management"
            }

            fifa = container "Fifa" "LangGraph + MCP" "World Cup data and scoring dashboard" {
                fifaPerception = component "Perception" "Input normalization and intent extraction" "LLM prompt layer"
                fifaCognition = component "Cognition" "Reasoning, planning, and tool selection" "LLM orchestration"
                fifaAction = component "Action" "Tool execution and external service integration" "APIs / MCP / retrieval"
                fifaMemory = component "Memory" "Session state and knowledge persistence" "Vector stores / state management"
            }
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

        container platform "Containers" {
            include *
            autoLayout lr
        }

        component odyssey "OdysseyComponents" {
            include *
            autoLayout tb
        }

        component remedy "RemedyComponents" {
            include *
            autoLayout tb
        }

        component nexus "NexusComponents" {
            include *
            autoLayout tb
        }

        component athena "AthenaComponents" {
            include *
            autoLayout tb
        }

        component fifa "FifaComponents" {
            include *
            autoLayout tb
        }

        theme default
    }
}
