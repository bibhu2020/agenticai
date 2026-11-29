# Interview Practice & Review Plan

## 📅 7-Day Interview Prep Schedule

### Day 1: Foundation (2-3 hours)
**Goal**: Understand your own architecture deeply

- [ ] Read `INTERVIEW_PREP.md` (this full guide)
- [ ] Walk through each app code (10 min each):
  - `src/odyssey/app.py` (travel planner)
  - `src/remedy/app.py` (healthcare RAG)
  - `src/nexus/app.py` (orchestrator)
  - `src/athena/app.py` (research)
- [ ] Review `design/architecture_v2/layers/` (from-scratch version)
- [ ] Take notes on: *What is this app doing? What problem does it solve?*

**Deliverable**: Can you do 3-min explanation of each app from memory?

---

### Day 2: Patterns (2-3 hours)
**Goal**: Master the patterns

- [ ] Study ReAct pattern:
  - Perception → Cognition → Action → Observe → Repeat
  - Where used: Odyssey, Remedy
  - When to use: Linear workflows
  
- [ ] Study LangGraph pattern:
  - State machine with nodes, edges, conditionals
  - Where used: Athena, FIFA, News
  - When to use: Complex branching, loops
  
- [ ] Study Orchestrator pattern:
  - Master agent + Specialist agents
  - Where used: Nexus
  - When to use: Multiple domains
  
- [ ] Practice explaining each in 1 minute

**Deliverable**: Whiteboard diagram for each pattern

---

### Day 3: Framework Decisions (2-3 hours)
**Goal**: Own your framework choices

- [ ] Create a decision matrix:
  ```
  Framework | Odyssey | Remedy | Athena | Nexus | FIFA
  ---|---|---|---|---|---
  Tool Use | Best | Ok | Poor | Best | Ok
  Guardrails | Best | Ok | Poor | Best | Ok
  State Management | Ok | Poor | Best | Poor | Best
  RAG Integration | Ok | Best | Ok | Ok | Poor
  ```

- [ ] For each framework, know:
  - Best-case use (when it shines)
  - Worst-case use (when it struggles)
  - Cost (complexity, team knowledge)
  - Maturity (stability, docs, community)

- [ ] Prepare your answer to: "Why multiple frameworks?"

**Deliverable**: Decision matrix + 2-min explanation

---

### Day 4: Deep Dives (2-3 hours)
**Goal**: Answer tough technical questions

Read through `QUESTIONS_ANSWERS.md`:
- [ ] Q1: Describe layered architecture (practice 2 min)
- [ ] Q3: ReAct vs LangGraph (practice 2 min)
- [ ] Q4: Prevent hallucinations (practice 2 min)
- [ ] Q5: Multiple frameworks (practice 2 min)
- [ ] Q6: Scale to 100k users (practice 3 min)

For each, write your own answer before reading the sample. Then compare.

**Deliverable**: Personal notes on each question

---

### Day 5: Storytelling (2 hours)
**Goal**: Practice talking about your project

- [ ] Do 5-minute overview (from memory):
  - What problem does this project solve?
  - What's your tech stack?
  - What are you proud of?
  - What would you do differently?

- [ ] Do 15-minute deep dive:
  - How does Odyssey work end-to-end?
  - How does Remedy prevent hallucinations?
  - Why did you iterate through V1-V4?

- [ ] Do Q&A simulation:
  - Have someone ask you random questions from the interview guide
  - Try to answer without looking at notes
  - Record yourself (listen to it, painful but effective)

**Deliverable**: Recorded 5-min and 15-min explanations

---

### Day 6: Failure & Vision (2 hours)
**Goal**: Practice impactful narratives

- [ ] Prepare 3 failure stories:
  - Challenge you faced
  - How you diagnosed it
  - How you fixed it
  - What you learned
  - Example: Budget guardrail bug (see QUESTIONS_ANSWERS Q10)

- [ ] Prepare your 3-month vision:
  - Evaluation framework
  - Multi-modal support
  - Advanced RAG
  - Why these? Why this order?

- [ ] Practice both in 2 minutes each

**Deliverable**: Written 3 failure stories + 3-month vision

---

### Day 7: Full Simulation (2-3 hours)
**Goal**: Interview-like pressure test

- [ ] Full mock interview (60-90 min):
  - 5 min: "Tell me about this project"
  - 15 min: Deep dive (Odyssey or Remedy)
  - 15 min: Architecture decisions (framework choice)
  - 15 min: Scaling/production concerns
  - 10 min: Vision/future
  - 5 min: Questions for interviewer

- [ ] Have someone interview you if possible
- [ ] Or record yourself answering questions
- [ ] Rate yourself (1-5):
  - Clarity (did I explain clearly?)
  - Depth (did I show understanding?)
  - Confidence (did I sound prepared?)
  - Humility (did I acknowledge gaps?)

**Deliverable**: Mock interview recording + self-assessment

---

## 🎯 Day-of-Interview Checklist

**Morning of**:
- [ ] Re-read your 30-second elevator pitch (QUICK_REFERENCE.md)
- [ ] Re-read Tier 1 questions (QUESTIONS_ANSWERS.md)
- [ ] Don't cram; just remind yourself of structure
- [ ] Eat well, get sleep (mental clarity matters)

**Right before**:
- [ ] Review 3 talking points you're most confident about
- [ ] Have your 5-min overview ready
- [ ] Remember: You built this. You understand it better than anyone.

---

## 💡 Practice Exercises

### Exercise 1: Whiteboard Explanation
**Time**: 5 minutes
**Setup**: Imagine a whiteboard
**Task**: Draw the 4-layer architecture, label each layer, explain responsibilities

**Success criteria**:
- Layers clearly separated
- Clear data flow
- Can explain each layer in 1 sentence
- Can give example from an app

---

### Exercise 2: Code Walkthrough
**Time**: 10 minutes
**Setup**: Have your IDE ready with `src/odyssey/app.py` open
**Task**: Walk someone through how Odyssey works, pointing to actual code

**Success criteria**:
- Can find relevant code quickly
- Can explain what each part does
- Can relate code back to architecture pattern
- Can answer: "Why is it done this way?"

---

### Exercise 3: Framework Comparison
**Time**: 5 minutes
**Setup**: Three frameworks: OpenAI Agents, LangChain, LangGraph
**Task**: For each framework, answer:
- When would you use this?
- What's the killer feature?
- What's the tradeoff?

**Success criteria**:
- Can differentiate them clearly
- Can make a recommendation for a given use case
- Can defend your recommendation

---

### Exercise 4: Scaling Scenario
**Time**: 10 minutes
**Setup**: Interviewer says: "Your app goes viral. You have 100k concurrent users."
**Task**: What breaks first? How do you fix it? (in priority order)

**Success criteria**:
- Can identify 3+ bottlenecks
- Can propose solutions (not vague)
- Can discuss tradeoffs
- Can estimate cost

---

### Exercise 5: Failure Story
**Time**: 5 minutes
**Setup**: Pick the hardest problem you faced
**Task**: Tell the story with structure:
- Problem → Diagnosis → Solution → Learning

**Success criteria**:
- Story is compelling (not boring recap)
- Shows problem-solving mindset
- Shows learning (not just "I was right")
- Relevant to interview context

---

## 📊 Self-Assessment Rubric

### Clarity (Communication)
- [ ] 5: Explains clearly, no jargon, answers match question
- [ ] 4: Clear explanation, minor jargon, mostly answers question
- [ ] 3: Somewhat clear, some jargon, answers part of question
- [ ] 2: Unclear, too much jargon, doesn't quite answer
- [ ] 1: Confusing, lost interviewer

### Depth (Technical Understanding)
- [ ] 5: Can explain tradeoffs, alternatives, edge cases
- [ ] 4: Can explain decision-making, some tradeoff awareness
- [ ] 3: Can explain basic approach, some depth
- [ ] 2: Basic understanding, little depth
- [ ] 1: Surface-level understanding

### Confidence (Ownership)
- [ ] 5: Owns decisions, speaks with authority, no hedging
- [ ] 4: Mostly confident, minor hedging
- [ ] 3: Somewhat confident, some hedging
- [ ] 2: Lacks confidence, over-hedging ("I think...", "Maybe...")
- [ ] 1: No confidence, defensive

### Humility (Growth Mindset)
- [ ] 5: Acknowledges gaps, explains what you'd improve, learning focus
- [ ] 4: Mostly owns mistakes, some awareness of gaps
- [ ] 3: Neutral stance on mistakes
- [ ] 2: Defensive about mistakes
- [ ] 1: Never wrong, no growth mindset

### Goal**: Aim for 5/5 on Clarity + Depth, 4-5 on Confidence + Humility

---

## 🚨 Common Mistakes to Avoid

### Mistake 1: Over-explaining
**What happens**: "Let me tell you everything about the system..."
**Interviewer thinks**: "They don't know how to prioritize"
**Fix**: Answer the question asked, offer to go deeper: "Does that make sense, or would you like me to explain the RAG part?"

---

### Mistake 2: Vague answers
**What happens**: "We use multiple frameworks because they're all useful"
**Interviewer thinks**: "They haven't thought about tradeoffs"
**Fix**: Give specific examples: "Odyssey uses OpenAI Agents for native guardrails. Athena uses LangGraph because research workflows need state management and conditional branching."

---

### Mistake 3: Bluffing
**What happens**: "I've done X" (but you haven't, really)
**Interviewer thinks**: "They're dishonest"
**Fix**: Be specific: "I haven't implemented prompt caching, but I'd approach it by..."

---

### Mistake 4: Defensive
**What happens**: "The database bottleneck isn't important because..."
**Interviewer thinks**: "They're not thinking like an architect"
**Fix**: Own it: "SQLite won't scale to 100k users. That's a known gap. At that scale, I'd migrate to Redis."

---

### Mistake 5: Not asking clarifying questions
**What happens**: Interviewer asks vague question, you assume what they meant
**Interviewer thinks**: "They don't debug properly"
**Fix**: "When you say scale to 100k users, do you mean concurrent or total registered?"

---

## 📚 Study Materials in Your Repo

**Must Read**:
1. [CLAUDE.md](CLAUDE.md) - How to run the project
2. [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Patterns at a glance
3. [QUESTIONS_ANSWERS.md](QUESTIONS_ANSWERS.md) - Q&A with explanations

**Must Review**:
- [src/odyssey/app.py](src/odyssey/app.py) - Simplest app
- [src/remedy/rag.py](src/remedy/rag.py) - RAG implementation
- [design/architecture_v2/layers/](design/architecture_v2/layers/) - Core patterns

**Nice to Have**:
- [notebooks/langgraph/](notebooks/langgraph/) - LangGraph examples
- [src/nexus/orchestrator.py](src/nexus/orchestrator.py) - Multi-agent pattern

---

## 🎬 What to Bring / Have Ready

- [ ] Laptop with project open (GitHub or local)
- [ ] IDE ready to show code
- [ ] Notepad for whiteboarding
- [ ] 1 page cheat sheet with:
  - App list + what each does
  - Framework matrix
  - 3-layer architecture diagram
  - Your 3-month vision

---

## 💬 Practice Questions Bank

**Easy** (Warm-up):
1. "What does Odyssey do?"
2. "Name 3 apps in your project"
3. "What's the main tech stack?"

**Medium** (Expected):
4. "Walk me through how Odyssey works"
5. "How do you prevent hallucinations?"
6. "Why multiple frameworks?"
7. "ReAct vs LangGraph?"

**Hard** (Depth):
8. "How would you scale to 100k users?"
9. "What's a failure you learned from?"
10. "What would you build next?"
11. "Defend a controversial decision"
12. "How do you evaluate agents?"

**Curveballs** (Rare but possible):
13. "Why not use LangChain for everything?"
14. "How do you handle multi-language support?"
15. "What about fine-tuning instead of RAG?"
16. "How do you prevent prompt injection?"
17. "Cost model: what's your revenue vs. LLM costs?"

---

## 🔄 Spaced Repetition Schedule

**For retention, review these on schedule**:

**Day 0** (Today):
- Read all 4 documents once

**Day 2**:
- Review QUICK_REFERENCE.md
- Practice 3 apps explanations

**Day 4**:
- Review INTERVIEW_PREP.md sections on patterns
- Do Exercise 1 (whiteboard)

**Day 5**:
- Review QUESTIONS_ANSWERS.md (Tier 1 & 2)
- Do Exercise 2 (code walkthrough)

**Day 6**:
- Full mock interview
- Review challenging questions

**Day 7** (Morning of):
- Re-read elevator pitch (30 sec)
- Skim Tier 1 questions (5 min)
- You're ready

---

## 🎯 Final Mindset

**Remember**:
- You've built something substantial
- You understand this project better than anyone
- An interview is a conversation, not an interrogation
- Show your thinking, not just your answers
- Be honest about gaps; they respect it
- Confidence comes from preparation

**You've got this.** 🚀

---

## Appendix: Quick Commands

To refresh your memory of the project:

```bash
# List all apps
python run.py --list

# Run an app
python run.py odyssey       # Travel planner
python run.py remedy        # Healthcare RAG
python run.py nexus         # Multi-agent orchestrator

# Run tests
pytest tests/

# Explore code
ls src/                     # See all apps
ls design/                  # See architecture versions
ls notebooks/               # See learning notebooks
```

---

**Good luck! You've prepared well. Now go show them what you've built. 💪**
