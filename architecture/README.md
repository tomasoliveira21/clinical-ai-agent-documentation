# Architecture alternatives to investigate

Status: working hypothesis, with no technology selection or approved architecture.

A useful conceptual separation distinguishes patient facts, pharmacological knowledge, and response composition. A response or alert would need to identify the evidence used and the point in time it refers to. This proposal will be revised after the spikes.

Before selecting components, determine:

- What can be answered through a structured query, and what requires text retrieval?
- How should conflicting sources be combined without assuming one is always correct?
- Which rules are explicit, and which tasks depend on an LLM?
- What happens when information is missing or a medication is not covered by the knowledge base?
- Is a fixed workflow sufficient, or is there a measurable benefit from dynamic tool selection?

Create a decision record only when an actual decision has been made. Suggested fields: context, alternatives, evidence, choice, consequences, and conditions for reconsideration. For now, LangGraph, LlamaIndex, Qdrant, and other technologies mentioned in the proposal remain candidates.
