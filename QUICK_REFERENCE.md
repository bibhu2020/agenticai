# Quick Interview Reference Guide

## 🎯 30-Second Elevator Pitch

**AgenticAI** is a production-grade **10-app monorepo** demonstrating enterprise AI architecture:
- **Layered design**: Perception → Cognition → Action → Memory
- **Pattern diversity**: ReAct loops, graph-based workflows, multi-agent orchestration
- **Framework polyglot**: OpenAI Agents SDK, LangChain, LangGraph, Phidata
- **Real concerns**: RAG, guardrails, tracing, cost control, deployment

**Key apps**: Travel planner (Odyssey), Healthcare RAG (Remedy), Research coordinator (Athena), Multi-specialist orchestrator (Nexus), Real-time dashboards (FIFA, News).

---

## 📊 Application Matrix

```
┌─────────────┬──────────────────┬──────────────────┬────────────────┐
│ App         │ Primary Pattern  │ Framework        │ Key Challenge  │
├─────────────┼──────────────────┼──────────────────┼────────────────┤
│ Odyssey     │ ReAct + Tools    │ OpenAI Agents    │ Budget control │
│ Remedy      │ RAG + Chain      │ LangChain        │ Hallucinations │
│ Nexus       │ Orchestrator     │ OpenAI Agents    │ Aggregation    │
│ Athena      │ Plan-Research    │ LangGraph        │ Long workflows │
│ FIFA/News   │ Streaming Graph  │ LangGraph + MCP  │ Real-time upd. │
│ Waypoint    │ API Agent        │ Phidata+FastAPI  │ API contracts  │
└─────────────┴──────────────────┴──────────────────┴────────────────┘
```

---

## 🏗️ Layered Architecture (Universal)

```
┌──────────────────────────────────────────┐
│ PERCEPTION: Input → Parse → Normalize   │  ← Stateless
│ (extract text, validate schema, etc)     │
└─────────────────┬───────────────────────┘
                  ↓
┌──────────────────────────────────────────┐
│ COGNITION: LLM → Reasoning → Decision   │  ← Core logic
│ (call tools? handoff? answer?)           │
└─────────────────┬───────────────────────┘
                  ↓
┌──────────────────────────────────────────┐
│ ACTION: Execute tool(s) + Side effects  │  ← Functional
│ (API call, DB write, RAG search)         │
└─────────────────┬───────────────────────┘
                  ↓
┌──────────────────────────────────────────┐
│ MEMORY: Store results + Conversation    │  ← Persistent
│ (conversation history, user context)     │
└──────────────────────────────────────────┘
```

**Benefits**: Each layer testable independently, swappable LLMs/tools, clear responsibilities.

---

## 🤖 Agent Pattern Cheat Sheet

### ReAct (Odyssey, Remedy)
```
Loop {
  1. Think: What tool do I need?
  2. Act:   Call tool with params
  3. Observe: Tool output
  4. Decide: Answer ready or repeat?
}
```
**Use when**: Linear workflows, simple tool sequences
**NOT when**: Branching logic, complex state

---

### Graph (Athena, FIFA)
```
State = {user_query, research_results, draft}

Nodes:
  - research_node: Search + retrieve
  - synthesis_node: Combine results
  - review_node: Quality check
  - output_node: Format response

Edges:
  - Entry → research
  - research → (quality_ok?) → synthesis OR retry_research
  - synthesis → review → (good?) → output OR revise
```
**Use when**: Complex branching, multiple paths, loops
**Benefit**: Testable node-by-node, easy to add breakpoints

---

### Orchestrator (Nexus)
```
Master Agent
  ├─ Finance Specialist Agent → Stock data
  ├─ News Specialist Agent   → News articles
  └─ Research Specialist     → Deep analysis
       ↓
Master aggregates → Synthesis → Response
```
**Use when**: Different domains need experts
**Benefit**: Specialists are more accurate, easier to replace

---

## 🔑 Key Technical Decisions

### LLM Provider Abstraction
```python
def get_llm(provider="openai", model="gpt-4o-mini"):
    return client_for(provider, base_url, api_key)
```
**Why**: Vendor independence, cost flexibility, fallback strategies

**Providers supported**:
- OpenAI (base)
- Google (via OpenAI-compatible endpoint)
- Groq (via OpenAI-compatible endpoint)
- Ollama (local, no key)

---

### RAG Implementation (Remedy)
```
Healthcare PDFs
    ↓ [PyMuPDF parse]
Documents
    ↓ [sentence-transformers embed]
ChromaDB
    ↓ [cosine similarity search]
Top-K results
    ↓ [filter by threshold ≤ 0.8]
Confidence-filtered results
    ↓ [fallback: web search if no results]
Response
```

**Why threshold?** Prevents "confident wrong answer" hallucinations

---

### Guardrails (Safety Layers)
```
INPUT GUARDRAIL (before LLM)
  └─ Budget check (Odyssey: "total < $5000?")
     └─ Constraint violation? → Reject

EXECUTION GUARDRAIL (after tool)
  └─ Result validation
     └─ Invalid? → Retry or fallback

OUTPUT GUARDRAIL (before user)
  └─ Format check (structured outputs)
     └─ Invalid? → Regenerate
```

---

## 💰 Cost Management Patterns

| Pattern | Where | Benefit |
|---------|-------|---------|
| Use `gpt-4o-mini` by default | All apps | 50-70% cost reduction |
| RAG instead of fine-tuning | Remedy | No training cost |
| Guardrails prevent loops | Odyssey | Predictable cost per request |
| Caching results | Athena | Avoid duplicate work |
| Streaming responses | FIFA, News | Show results earlier, better UX |

---

## 🧪 Testing Patterns

### Unit Test (Single Layer)
```python
def test_perception():
    state = perception.perceive("Hello")
    assert state.user_input == "Hello"
    assert state.timestamp is not None
```

### Integration Test (with Mock LLM)
```python
def test_odyssey_flow(mock_llm):
    mock_llm.return_value = TravelPlan(flights=[...])
    result = travel_agent.run(user_input)
    assert len(result.flights) > 0
```

### End-to-End (Real LLM)
```python
def test_odyssey_e2e():
    result = app.run("Plan trip to Paris")
    # Expensive! Use sparingly
```

---

## 🚨 Common Failure Modes (Be Ready to Discuss)

| Failure | Symptom | Fix |
|---------|---------|-----|
| **Hallucination** | LLM invents facts | RAG + confidence thresholds + web fallback |
| **Tool Error** | API down | Graceful degradation + retry logic + timeout |
| **Token Overflow** | Context limit hit | Summarization + sliding window + chunking |
| **Cost Explosion** | Unexpected $$ bill | Guardrails + rate limits + monitoring |
| **Latency** | Slow response | Streaming + caching + async + parallel tools |
| **State Loss** | Conversation forgotten | Session persistence (SQLite/Redis) |

---

## 📊 Complexity Spectrum

```
SIMPLE (Good for interview start)
  └─ Odyssey (3 tools, linear flow)
       └─ Remedy (RAG + fallback)
           └─ Nexus (3-agent orchestration)
               └─ Athena (graph + PDF generation)
COMPLEX (Deep technical discussion)
```

**Interview strategy**: Start simple, add complexity based on interviewer interest

---

## 🎓 Architecture Evolution Talking Points

| Version | Paradigm | Why | Tradeoff |
|---------|----------|-----|----------|
| V1 | From-scratch | Learn basics | Fragile, slow |
| V2 | SDK wrappers | Real tool use | Lock-in starts |
| V3 | Graph-based | Complex flows | Steeper learning curve |
| V4 | Polyglot | Best per problem | Team expertise needed |

**Interview angle**: "We didn't commit to one framework; we evolved based on problem requirements."

---

## 🔍 Code Locations for Quick Reference

```
Layers/Patterns:
  design/architecture_v2/layers/
    ├─ perception.py
    ├─ cognition.py
    ├─ action.py
    └─ memory.py
  design/architecture_v2/patterns/react_agent.py
  design/architecture_v3/patterns/ (LangGraph)

Applications:
  src/odyssey/          (simplest: travel)
  src/remedy/           (RAG: healthcare)
  src/nexus/            (orchestrator)
  src/athena/           (complex workflow)
  src/fifa/backend/     (MCP + LangGraph)

Key Files to Deep Dive:
  src/remedy/rag.py                    (RAG retrieval)
  src/remedy/healthcare_agent.py       (LangGraph example)
  src/odyssey/aagents/travel_agent.py (tool composition)
  src/odyssey/llm.py                   (provider abstraction)
  src/nexus/orchestrator.py            (multi-agent)
```

---

## 🎤 Interview Response Templates

### "Walk me through Odyssey"
> "User provides travel destination. Odyssey uses ReAct pattern: First, agents perceives the input and normalizes it. Then cognition layer decides to call three tools in sequence: (1) weather forecast for destination, (2) flight search, (3) hotel search. After each tool returns, agent observes results and decides whether to continue or answer. Finally, results are composed into a structured TravelPlan object with flights, hotels, weather, and activities. Throughout, a budget guardrail prevents overspending."

### "How do you ensure Remedy is accurate?"
> "Three layers of safety: First, RAG search only returns results above a confidence threshold—if nothing matches well enough, we skip RAG. Second, we fall back to web search for current guidelines. Third, we ask the LLM to cite sources and reason through answers. We also filter outputs for medical disclaimers. This isn't perfect, but it prevents 'confidently wrong' answers."

### "Why not use one framework?"
> "Different problems benefit from different abstractions. Odyssey benefits from OpenAI Agents SDK's native tool use and guardrails. Athena benefits from LangGraph's state management for complex research workflows. Remedy benefits from LangChain's mature RAG patterns. We optimize for correctness and developer velocity, not framework consistency."

### "How would you scale to 100k users?"
> "Database session storage (SQLite) becomes a bottleneck—migrate to Redis. LLM rate limits become real—add queue + retry layer. Cost becomes visible—add monitoring dashboard. Tool availability becomes critical—make tools microservices. Caching becomes valuable—add prompt caching for repeated queries."

---

## ✨ Standout Points to Mention

1. **Production thinking**: Guardrails, tracing, cost control, not just "it works"
2. **Framework pragmatism**: Multiple tools per job, not religious about one
3. **Evolution of thinking**: V1 to V4 shows learning, not flip-flopping
4. **Real challenges**: Hallucination, cost, latency addressed concretely
5. **Domain variation**: Different apps for different challenges (travel ≠ healthcare ≠ finance)

---

## ⏱️ Time Management

- **5 min**: Elevator pitch + portfolio overview
- **10 min**: Deep dive on Odyssey (simplest app)
- **10 min**: Add complexity: Remedy (RAG) or Nexus (orchestration)
- **5 min**: Architectural decisions + tradeoffs
- **5 min**: Scaling + production concerns

---

## 🎯 What Interviewers Look For

- ✅ **Systems thinking**: How do layers work together?
- ✅ **Trade-off reasoning**: Why framework X over Y?
- ✅ **Production awareness**: Cost, monitoring, failures?
- ✅ **Learning mindset**: V1-V4 evolution
- ✅ **Practical examples**: Can cite specific code
- ✅ **Problem framing**: What would you do differently?

---

**Final tip**: You built this yourself. Own the decisions, own the learnings. Interviewers want to see confidence + humility (what you'd improve).**

Good luck! 🚀
