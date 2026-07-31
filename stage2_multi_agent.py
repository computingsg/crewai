"""
Stage 2 — A real crew: multiple agents collaborating
=====================================================
New concepts on top of Stage 1:
  * Multiple specialised agents (division of labour)
  * A pipeline of tasks run with Process.sequential
  * context=[...] — passing one task's output into the next
  * Different personas steering the SAME model to behave differently

The workflow:  Researcher  ->  Writer  ->  Editor
  (gather facts)   (draft a post)   (polish + verdict)

Run it:
  python stage2_multi_agent.py
"""

from crewai import Agent, Task, Crew, Process, LLM

local_llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434",
)

# ---------------------------------------------------------------------------
# 1. Three specialists. Note: same model, different personas.
#    In agentic AI, splitting work across focused roles usually beats
#    one giant do-everything prompt.
# ---------------------------------------------------------------------------
researcher = Agent(
    role="Research Analyst",
    goal="Gather accurate, well-organised key facts about a topic",
    backstory=(
        "You are a meticulous analyst. You produce structured factual notes: "
        "definitions, how things work, real examples, and common misconceptions. "
        "You never pad your notes with fluff."
    ),
    llm=local_llm,
    verbose=True,
)

writer = Agent(
    role="Tech Blog Writer",
    goal="Turn research notes into an engaging, beginner-friendly blog post",
    backstory=(
        "You are a popular tech blogger. You write with warmth and clarity, "
        "open with a hook, and always ground explanations in the research "
        "notes you are given — you do not invent facts."
    ),
    llm=local_llm,
    verbose=True,
)

editor = Agent(
    role="Senior Editor",
    goal="Polish drafts for clarity and accuracy, and flag anything dubious",
    backstory=(
        "You are a sharp but fair editor. You tighten wording, fix structure, "
        "and call out claims that are unsupported by the research notes."
    ),
    llm=local_llm,
    verbose=True,
)

# ---------------------------------------------------------------------------
# 2. Three tasks forming a pipeline.
#    'context' is the hand-off mechanism: it injects the earlier task's
#    output into the later agent's prompt.
# ---------------------------------------------------------------------------
research_task = Task(
    description=(
        "Research the topic '{topic}'. Produce structured notes with: "
        "a one-line definition, how it works (3-5 points), 2 real-world "
        "examples, and 2 common misconceptions."
    ),
    expected_output="Structured research notes with the four sections above.",
    agent=researcher,
)

writing_task = Task(
    description=(
        "Using ONLY the research notes provided, write a ~400-word "
        "beginner-friendly blog post about '{topic}'. Open with a hook, "
        "explain the core idea with one analogy, and end with a takeaway."
    ),
    expected_output="A ~400-word blog post in markdown with a title.",
    agent=writer,
    context=[research_task],          # <-- hand-off #1: notes -> writer
)

editing_task = Task(
    description=(
        "Edit the draft blog post: improve clarity and flow, fix any "
        "structural issues, and verify every claim appears in the research "
        "notes. End with a 2-line editor's verdict."
    ),
    expected_output="The polished final post, followed by an editor's verdict.",
    agent=editor,
    context=[research_task, writing_task],   # <-- hand-off #2: both feed the editor
    output_file="final_post.md",             # the finished post lands on disk
)

# ---------------------------------------------------------------------------
# 3. The Crew: sequential process = tasks run in order, like an assembly line.
#    (CrewAI also has Process.hierarchical, where a manager agent delegates —
#     try that once this feels comfortable.)
# ---------------------------------------------------------------------------
crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, writing_task, editing_task],
    process=Process.sequential,
    verbose=True,
)

if __name__ == "__main__":
    result = crew.kickoff(inputs={"topic": "how multi-agent AI systems work"})

    print("\n" + "=" * 60)
    print("FINAL RESULT (also saved to final_post.md)")
    print("=" * 60)
    print(result)
