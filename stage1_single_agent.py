"""
Stage 1 — Your first AI agent (a "crew of one")
================================================
Concepts introduced here:
  * Agent  — an LLM given a persona (role, goal, backstory)
  * Task   — a unit of work with a clear expected output
  * Crew   — the container that runs agents + tasks
  * kickoff() — starts the run

Run it:
  1. Make sure Ollama is running:  ollama serve   (usually starts automatically)
  2. Pull the model once:          ollama pull llama3.2
  3. python stage1_single_agent.py
"""

from crewai import Agent, Task, Crew, LLM

# ---------------------------------------------------------------------------
# 1. The "brain": point CrewAI at your local Ollama model.
#    No API key, no cost — everything runs on your machine.
# ---------------------------------------------------------------------------
local_llm = LLM(
    model="ollama/llama3.2",          # format is "ollama/<model-name>"
    base_url="http://localhost:11434" # Ollama's default local endpoint
)

# ---------------------------------------------------------------------------
# 2. The Agent: an LLM wrapped in a persona.
#    The role/goal/backstory become part of the prompt on every call —
#    this is what makes the same model behave like a specialist.
# ---------------------------------------------------------------------------
explainer = Agent(
    role="Patient Tech Explainer",
    goal="Explain technical topics so a curious beginner truly understands them",
    backstory=(
        "You are a former university lecturer famous for making hard ideas "
        "feel simple. You love analogies and always give concrete examples."
    ),
    llm=local_llm,
    verbose=True,   # print the agent's thinking so you can watch it work
)

# ---------------------------------------------------------------------------
# 3. The Task: what you actually want done.
#    'expected_output' matters a lot — it's how the agent knows it's finished.
# ---------------------------------------------------------------------------
explain_task = Task(
    description=(
        "Explain the topic '{topic}' to a smart beginner. "
        "Use one everyday analogy, then a short plain-language explanation, "
        "then 3 key takeaways."
    ),
    expected_output=(
        "A short article with: an analogy paragraph, an explanation "
        "paragraph, and a bulleted list of 3 takeaways."
    ),
    agent=explainer,
)

# ---------------------------------------------------------------------------
# 4. The Crew: even one agent needs a crew to run in.
# ---------------------------------------------------------------------------
crew = Crew(
    agents=[explainer],
    tasks=[explain_task],
    verbose=True,
)

if __name__ == "__main__":
    # {topic} inside the task description is filled in from these inputs
    result = crew.kickoff(inputs={"topic": "what an AI agent is"})

    print("\n" + "=" * 60)
    print("FINAL RESULT")
    print("=" * 60)
    print(result)
