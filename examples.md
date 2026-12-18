# RAG Knowledge Base — Tested Examples

This file contains five questions tested using the Agentic AI & Intelligent AI Agents knowledge base.

## Example 1: Agentic AI Fundamentals

**Question:** What are agentic AI systems?

**Answer:**

Agentic AI systems are artificial intelligence systems that can work toward a defined goal by making decisions, planning steps, and using available tools. Unlike a traditional chatbot that mainly responds to a user's prompt, an AI agent can perform multiple actions to complete a task.

**Citations:**
- `01_agentic_ai_fundamentals.md`
- `01_agentic_ai_fundamentals.md::chunk-001`

## Example 2: AI Agent Architecture

**Question:** What are the main components of an AI agent architecture?

**Answer:**

The main components of an AI agent architecture are:

1. User Interface
2. Agent Orchestrator
3. Language Model
4. Tools and External Services
5. Memory and State
6. Monitoring and Guardrails

**Citations:**
- `02_agent_architecture.md::chunk-002`
- `02_agent_architecture.md::chunk-003`
- `02_agent_architecture.md::chunk-004`

## Example 3: Tool and Function Calling

**Question:** How do AI agents use tools?

**Answer:**

AI agents use tools by embedding tool calls into their planning-and-reasoning loop. The model determines whether a tool is needed, generates a call with the required arguments, and the surrounding application validates and executes it. The result is returned to the model, which interprets the output and decides whether to respond or invoke another tool.

This cycle allows agents to retrieve information, perform calculations, query databases, and extend their capabilities beyond their internal knowledge.

**Citations:**
- `04_tool_and_function_calling.md::chunk-001`
- `04_tool_and_function_calling.md::chunk-004`
- `03_agent_planning_and_reasoning.md::chunk-005`
- `03_agent_planning_and_reasoning.md::chunk-002`
- `01_agentic_ai_fundamentals.md::chunk-005`

## Example 4: Model Context Protocol

**Question:** What is the Model Context Protocol and why is it useful?

**Answer:**

The Model Context Protocol (MCP) is an open protocol that standardizes how AI applications connect with external tools, data sources, and services. It provides a common communication approach, allowing AI applications to interact with different systems without requiring a separate integration design for each service.

It is useful because it makes integrations more reusable and easier to maintain.

**Citations:**
- `06_model_context_protocol.md::chunk-001`
- `06_model_context_protocol.md::chunk-002`

## Example 5: Unsupported Question and Refusal

**Question:** What is the capital city of Mars?

**Answer:**

The answer is not covered in the knowledge base.

**Citations:** None (`[]`)

**Expected behavior:** The system refuses to invent an answer when the retrieved documents do not provide sufficient information.

---

## Test Summary

| Test | Expected behavior | Result |
|---|---|---|
| Agentic AI fundamentals | Relevant answer with citation | PASS |
| AI agent architecture | Complete component list with citations | PASS |
| Tool calling | Explanation with supporting citations | PASS |
| Model Context Protocol | Relevant answer with citations | PASS |
| Unsupported question | Refusal with empty citations | PASS |

All five examples were tested using the project's `ask.py` command-line interface.