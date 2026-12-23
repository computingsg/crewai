// ---------- tabs ----------
const tabs = document.querySelectorAll('.tab');
const panels = document.querySelectorAll('.panel');
function go(id) {
  tabs.forEach(t => t.classList.toggle('active', t.dataset.panel === id));
  panels.forEach(p => p.classList.toggle('active', p.id === id));
  window.scrollTo({ top: 0, behavior: 'smooth' });
}
tabs.forEach(t => t.addEventListener('click', () => go(t.dataset.panel)));

// ---------- concept cards ----------
const conceptInfo = {
  agent: '<b>Agent — a team member.</b> An LLM plus a <b>role</b>, <b>goal</b> and <b>backstory</b>, injected into the prompt on every call. That persona is what makes the same model behave like a specialist. Attach a brain with <code>llm=...</code> and set <code>verbose=True</code> to watch it think.',
  task: '<b>Task — a work ticket.</b> Instructions (<code>description</code>) plus a definition of done (<code>expected_output</code>). The expected output is doing real work: it tells the agent what “finished” looks like. Vague ones are the #1 cause of rambling agents.',
  crew: '<b>Crew — the team.</b> Wires agents to tasks and runs the show via <code>kickoff(inputs=...)</code>. Even a single agent runs inside a crew — a “crew of one” is perfectly valid, and it’s how Stage 1 works.',
  process: '<b>Process — the workflow.</b> <code>Process.sequential</code> runs tasks in declared order like an assembly line. <code>Process.hierarchical</code> adds a manager agent that decides who does what. Stage 2 uses sequential.',
  context: '<b>context — the hand-off.</b> <code>context=[research_task]</code> pipes one task’s output into the next task’s prompt. Explicit wiring instead of one long chat history — predictable, debuggable, and the key to grounding.'
};
const detail = document.getElementById('conceptDetail');
document.querySelectorAll('#conceptCards .card').forEach(c => {
  c.addEventListener('click', () => {
    const wasOpen = c.classList.contains('open');
    document.querySelectorAll('#conceptCards .card').forEach(x => x.classList.remove('open'));
    if (wasOpen) { detail.classList.remove('show'); return; }
    c.classList.add('open');
    detail.innerHTML = conceptInfo[c.dataset.key];
    detail.classList.add('show');
  });
});

// ---------- annotated code ----------
document.querySelectorAll('.aline.hot').forEach(l => {
  l.addEventListener('click', () => {
    document.getElementById(l.dataset.note).classList.toggle('show');
  });
});

// ---------- copy buttons ----------
document.querySelectorAll('.codebox').forEach(box => {
  const btn = box.querySelector('.copy');
  btn.addEventListener('click', () => {
    const text = box.querySelector('pre').innerText;
    const done = () => { btn.textContent = 'Copied ✓'; btn.classList.add('done');
      setTimeout(() => { btn.textContent = 'Copy'; btn.classList.remove('done'); }, 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(done);
    } else { done(); }
  });
});

// ---------- pipeline ----------
const agentInfo = {
  researcher: '<span class="tag">role: Research Analyst</span><span class="tag">task: research_task</span><dl><dt>Goal</dt><dd>Gather accurate, well-organised key facts about a topic.</dd><dt>Produces</dt><dd>Structured notes: a definition, how it works, real examples, common misconceptions.</dd><dt>Receives</dt><dd>Only the <code>{topic}</code> input — it starts the chain.</dd></dl>',
  writer: '<span class="tag">role: Tech Blog Writer</span><span class="tag">context: [research_task]</span><dl><dt>Goal</dt><dd>Turn research notes into an engaging, beginner-friendly ~400-word post.</dd><dt>Receives</dt><dd>The researcher’s notes, injected via <code>context</code> — and it’s instructed to use ONLY them (grounding).</dd><dt>Produces</dt><dd>A markdown draft with a hook, one analogy, and a takeaway.</dd></dl>',
  editor: '<span class="tag">role: Senior Editor</span><span class="tag">context: [research_task, writing_task]</span><span class="tag">output_file: final_post.md</span><dl><dt>Goal</dt><dd>Polish the draft and verify every claim appears in the research notes.</dd><dt>Receives</dt><dd>BOTH earlier outputs — notes to check against, draft to polish.</dd><dt>Produces</dt><dd>The final post plus a two-line editor’s verdict, saved to disk.</dd></dl>'
};
const aDetail = document.getElementById('agentDetail');
const nodes = document.querySelectorAll('#pipe .node');
nodes.forEach(n => {
  n.addEventListener('click', () => {
    const wasSel = n.classList.contains('sel');
    nodes.forEach(x => x.classList.remove('sel'));
    if (wasSel) { aDetail.classList.remove('show'); return; }
    n.classList.add('sel');
    aDetail.innerHTML = agentInfo[n.dataset.agent];
    aDetail.classList.add('show');
  });
});

// simulate: light up nodes in order
document.getElementById('runSim').addEventListener('click', () => {
  const order = ['researcher', 'writer', 'editor'];
  nodes.forEach(x => x.classList.remove('sel'));
  aDetail.classList.remove('show');
  order.forEach((key, i) => {
    setTimeout(() => {
      nodes.forEach(x => x.classList.remove('sel'));
      const n = document.querySelector(`#pipe .node[data-agent="${key}"]`);
      n.classList.add('sel');
      aDetail.innerHTML = agentInfo[key];
      aDetail.classList.add('show');
    }, i * 1400);
  });
});

// ---------- experiments ----------
document.querySelectorAll('.experiments').forEach(group => {
  const label = document.querySelector(`.progress[data-for="${group.id}"]`);
  const exps = group.querySelectorAll('.exp');
  group.addEventListener('click', e => {
    const exp = e.target.closest('.exp');
    if (!exp) return;
    exp.classList.toggle('done');
    const done = group.querySelectorAll('.exp.done').length;
    label.textContent = `${done} of ${exps.length} done` + (done === exps.length ? ' — nice! 🎉' : '');
  });
});
