# CrewAI Starter — Learn Agentic AI, One Stage at a Time

A tiny, free, fully-local starter project. You'll build a **single AI agent** first, then grow it into a **collaborating multi-agent crew** — and learn the core ideas of agentic AI along the way.

Everything runs on your own machine via [Ollama](https://ollama.com). No API keys, no cost.

## What is "agentic AI" anyway?

A plain LLM answers one prompt and stops. An **agent** is an LLM wrapped in a loop with a persona, a goal, and (optionally) tools — it can reason step by step, decide what to do next, and work until the goal is met.

**CrewAI**'s mental model maps onto a human team:

| CrewAI concept | Human equivalent | What it really is |
|---|---|---|
| `Agent` | A team member | An LLM + role, goal, backstory (injected into every prompt) |
| `Task` | A work ticket | Instructions + a definition of "done" (`expected_output`) |
| `Crew` | The team | Wires agents to tasks and runs the show |
| `Process` | The workflow | How tasks flow: sequential (assembly line) or hierarchical (manager delegates) |
| `context` | Handing over your work | Pipes one task's output into the next task's prompt |

## Setup (10 minutes, one time)

**1. Install Ollama** — download from [ollama.com](https://ollama.com) and install. It runs a local LLM server at `http://localhost:11434`.

**2. Pull a small model** (~2 GB):

```bash
ollama pull llama3.2
```

**3. Create a Python environment and install CrewAI** (Python 3.10–3.13):

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

That's it. No API keys needed.

## Stage 1 — A crew of one (`stage1_single_agent.py`)

```bash
python stage1_single_agent.py
```

You'll watch a single "Patient Tech Explainer" agent receive a task, think out loud (that's `verbose=True`), and produce a short article explaining what an AI agent is.

**What to pay attention to:**

The agent isn't a special model — it's your local `llama3.2` with a *persona wrapped around it*. The `role`, `goal`, and `backstory` are injected into the prompt on every call, which is why the output sounds like a patient lecturer rather than a generic chatbot.

The `expected_output` field on the Task is doing real work: it tells the agent what "finished" looks like. Vague expected outputs are the #1 cause of rambling agents.

`{topic}` in the task description is a template variable, filled in by `crew.kickoff(inputs={"topic": ...})` — this is how you reuse one crew for many inputs.

**Experiments to try before moving on:**

1. Change the `inputs` topic to something you're curious about.
2. Rewrite the backstory as "a sarcastic pirate" and rerun — watch the tone flip. That's the persona mechanism made visible.
3. Delete `expected_output`'s structure ("just explain it") and compare quality.

## Stage 2 — A real crew (`stage2_multi_agent.py`)

```bash
python stage2_multi_agent.py
```

Now three specialists collaborate on an assembly line:

```
Researcher ──notes──▶ Writer ──draft──▶ Editor ──▶ final_post.md
```

**The new ideas here:**

*Division of labour.* All three agents use the *same* llama3.2 model — only their personas differ. Splitting "research, then write, then edit" across focused roles usually beats one giant do-everything prompt, for the same reason it does with people: each step gets full attention and a clear standard of done.

*Hand-offs via `context`.* `writing_task` declares `context=[research_task]`, so the researcher's notes are injected into the writer's prompt. The editor gets *both* earlier outputs. This explicit wiring — rather than one long chat history — is what makes the workflow predictable and debuggable.

*Grounding.* The writer is instructed to use "ONLY the research notes," and the editor verifies claims against them. This is a baby version of how real agent systems fight hallucination: one agent's output becomes another agent's source of truth.

*`Process.sequential`.* Tasks run in declared order. CrewAI also offers `Process.hierarchical`, where a manager agent decides who does what — try it once this feels comfortable.

**Experiments to try:**

1. Change the topic in `kickoff(inputs=...)`.
2. Remove `context=[research_task]` from the writing task and rerun — watch the writer invent facts instead of using the notes. (Best "why context matters" lesson there is.)
3. Add a fourth agent — e.g. a "Skeptical Fact-Checker" between writer and editor.
4. Make the editor's verdict a rejection loop: ask it to output APPROVED/REJECTED and read about CrewAI *Flows* for how to act on it.

## Where to go next

Once both stages make sense, the natural next steps in CrewAI are: giving agents **tools** (web search, file reading — this is where agents start acting on the world, not just writing), `Process.hierarchical` with a manager agent, **memory** so crews remember across runs, and **Flows** for event-driven pipelines with branching logic. The [CrewAI docs](https://docs.crewai.com) cover each.

## Troubleshooting

Ollama connection errors mean the server isn't running — run `ollama serve` (or just open the Ollama app). Slow responses are normal on a laptop; llama3.2 is the speed/quality sweet spot, but `ollama pull qwen2.5:3b` is a good alternative. If output quality disappoints, remember you're driving a 3B-parameter model — the *workflow* lessons transfer unchanged to bigger models later; just swap the `LLM(...)` line.
