/**
 * Multi-Agent Teaser — Handler + Critic collaboration
 */

document.addEventListener('DOMContentLoaded', () => {
  const output = document.getElementById('multi-agent-output');
  const runBtn = document.getElementById('run-multi-agent');
  let selectedTask = '';
  let selectedSector = 'hospitality';

  document.querySelectorAll('.scenario-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.scenario-btn').forEach((b) => b.classList.remove('active-sector'));
      btn.classList.add('active-sector');
      selectedTask = btn.dataset.task;
      selectedSector = btn.dataset.sector;
    });
  });

  // Auto-select first scenario
  const first = document.querySelector('.scenario-btn');
  if (first) first.click();

  runBtn?.addEventListener('click', async () => {
    if (!selectedTask) {
      alert('Pick a scenario first.');
      return;
    }
    runBtn.disabled = true;
    output.innerHTML = '<div class="card text-center py-8 text-slate-500">Agents collaborating...</div>';

    try {
      const data = await apiPost('/api/multi-agent/run', {
        task: selectedTask,
        sector: selectedSector,
      });
      await renderDemo(data);
    } catch (err) {
      output.innerHTML = `<div class="card text-red-500">${escapeHtml(err.message)}</div>`;
    } finally {
      runBtn.disabled = false;
    }
  });

  async function renderDemo(data) {
    output.innerHTML = '';
    for (const step of data.steps) {
      const card = document.createElement('div');
      card.className = 'card phase-card';
      card.innerHTML = `
        <div class="flex items-center gap-2 mb-3">
          <span class="text-2xl">${step.emoji}</span>
          <h3 class="font-semibold">${escapeHtml(step.agent_name)} — ${escapeHtml(step.action)}</h3>
        </div>
        <div class="thinking-panel mb-3"><div class="thinking-container"></div></div>
        <div class="dynamic"></div>
      `;
      output.appendChild(card);

      await animateThinking(card.querySelector('.thinking-container'), step.thinking, 300);

      let flagsHtml = '';
      if (step.flags?.length) {
        flagsHtml = `<ul class="text-xs text-red-500 mb-2">${step.flags.map((f) => `<li>⚠ ${escapeHtml(f)}</li>`).join('')}</ul>`;
      }

      card.querySelector('.dynamic').innerHTML = `
        ${flagsHtml}
        <div class="output-panel mb-2">${escapeHtml(step.output)}</div>
        ${renderSenseiBlock(step.sensei, step.sensei_bonus)}
      `;
      card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      await delay(400);
    }

    const closing = document.createElement('div');
    closing.className = 'card phase-card border-green-400 dark:border-green-700 bg-green-500/5';
    closing.innerHTML = `
      <p class="text-sm text-slate-600 dark:text-slate-400 mb-3">${escapeHtml(data.lesson)}</p>
      ${renderSenseiBlock(data.sensei_closing, null)}
    `;
    output.appendChild(closing);
  }
});