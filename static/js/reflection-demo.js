/**
 * Reflection Demo — memory simulation + Sensei coaching
 */

document.addEventListener('DOMContentLoaded', () => {
  const taskInput = document.getElementById('task-input');
  const sectorSelect = document.getElementById('sector-select');
  const runBtn = document.getElementById('run-reflection');
  const output = document.getElementById('reflection-output');
  const promptMeter = document.getElementById('prompt-meter');
  const promptBar = document.getElementById('prompt-bar');
  const promptValue = document.getElementById('prompt-value');
  const agentBadge = document.getElementById('agent-badge');
  const memoryPanel = document.getElementById('memory-panel');
  const stmContent = document.getElementById('stm-content');
  const ltmContent = document.getElementById('ltm-content');
  const memoryReuseNote = document.getElementById('memory-reuse-note');

  document.querySelectorAll('.preset-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      taskInput.value = btn.dataset.task;
      sectorSelect.value = btn.dataset.sector;
    });
  });

  runBtn?.addEventListener('click', runSimulation);

  async function runSimulation() {
    const task = taskInput.value.trim();
    if (!task) {
      alert('Please enter a task description.');
      return;
    }

    runBtn.disabled = true;
    runBtn.textContent = 'Agent thinking...';
    output.innerHTML = '';
    promptMeter.classList.add('hidden');
    memoryPanel.classList.add('hidden');
    agentBadge.classList.add('hidden');

    try {
      const data = await apiPost('/api/reflection/run', { task, sector: sectorSelect.value });

      agentBadge.classList.remove('hidden');
      agentBadge.innerHTML = `${data.agent.emoji} <span>${data.agent.name}</span> <span class="text-slate-500 font-normal">— ${data.agent.title}</span>`;
      promptMeter.classList.remove('hidden');
      memoryPanel.classList.remove('hidden');

      for (const phase of data.phases) {
        updateMemoryPanel(phase.memory);
        await renderPhase(phase);
        await delay(300);
      }

      await renderClosing(data);
    } catch (err) {
      output.innerHTML = `<div class="card text-red-500">${escapeHtml(err.message)}</div>`;
    } finally {
      runBtn.disabled = false;
      runBtn.textContent = '▶ Run Reflection Loop';
    }
  }

  function updateMemoryPanel(memory) {
    if (!memory) return;
    const parsed = renderMemoryHtml(memory);
    stmContent.innerHTML = parsed.stm || '<span class="text-slate-400">—</span>';
    ltmContent.innerHTML = parsed.ltm || '<span class="text-slate-400">—</span>';
    if (memory.reuse_note) {
      memoryReuseNote.textContent = '♻️ ' + memory.reuse_note;
      memoryReuseNote.classList.remove('hidden');
    }
  }

  async function renderPhase(phase) {
    const card = document.createElement('div');
    card.className = 'card phase-card';
    output.appendChild(card);

    const isDraft = phase.phase === 'draft';
    if (isDraft) card.classList.add('border-orange-300', 'dark:border-orange-700');

    const header = isDraft
      ? `Draft v0 — ${phase.label}`
      : `Reflection ${phase.iteration} — ${phase.focus}`;

    card.innerHTML = `
      <div class="flex justify-between items-center mb-3">
        <h3 class="font-semibold">${escapeHtml(header)}</h3>
        <span class="text-xs px-2 py-1 rounded ${isDraft ? 'bg-orange-500/20 text-orange-600' : 'bg-brand-500/20 text-brand-600'}">
          ${phase.prompt_dependency}% prompt
        </span>
      </div>
      <div class="thinking-panel mb-3">
        <p class="text-xs font-semibold text-slate-500 mb-2">Agent thinking...</p>
        <div class="thinking-container"></div>
      </div>
      <div class="dynamic-content"></div>
    `;

    await animateThinking(card.querySelector('.thinking-container'), phase.thinking, 350);

    const dynamic = card.querySelector('.dynamic-content');
    const toolsHtml = renderToolCallsHtml(phase.tool_calls);
    const senseiHtml = renderSenseiHtml(phase.sensei);

    if (isDraft) {
      dynamic.innerHTML = `
        ${toolsHtml}
        <div class="output-panel mb-3">${escapeHtml(phase.output)}</div>
        <div class="agent-quip">${escapeHtml(phase.agent_quip)}</div>
        ${senseiHtml}
      `;
    } else {
      dynamic.innerHTML = `
        <div class="critique-box mb-3">🪞 <strong>Self-critique:</strong> "${escapeHtml(phase.critique)}"</div>
        <ul class="text-xs text-slate-500 mb-3 space-y-1">
          ${phase.changes.map((c) => `<li>✓ ${escapeHtml(c)}</li>`).join('')}
        </ul>
        ${toolsHtml}
        <div class="output-panel mb-3">${escapeHtml(phase.improved_output)}</div>
        <div class="agent-quip">${escapeHtml(phase.agent_quip)}</div>
        ${senseiHtml}
      `;
    }

    updatePromptMeter(phase.prompt_dependency);
    card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  async function renderClosing(data) {
    const replay = data.memory_replay || {};
    const card = document.createElement('div');
    card.className = 'card phase-card border-green-400 dark:border-green-700 bg-green-500/5';
    card.innerHTML = `
      <h3 class="font-semibold text-green-700 dark:text-green-400 mb-2">✓ Memory encoded — replay preview</h3>
      <div class="memory-replay-box mb-3 text-sm">
        <p><strong>Next time:</strong> ${escapeHtml(replay.scenario || '')}</p>
        <p class="mt-1">LTM auto-loads: <code class="text-xs">${escapeHtml(replay.long_term_hit || '')}</code></p>
        <p class="mt-1">Prompt: ${escapeHtml(replay.prompt_before || '')} → <strong>${escapeHtml(replay.prompt_after || '')}</strong></p>
        <p class="text-slate-500 text-xs mt-2">${escapeHtml(replay.message || '')}</p>
      </div>
      <div class="output-panel mb-3">${escapeHtml(data.final_output)}</div>
      <p class="text-sm text-slate-600 dark:text-slate-400 mb-3">${escapeHtml(data.lesson)}</p>
      <div class="agent-quip">${escapeHtml(data.closing_quip)}</div>
      ${renderSenseiHtml('🥋 Sensei: "STM cleared. LTM forever. That is the consulting pitch."')}
    `;
    output.appendChild(card);
    updatePromptMeter(data.final_prompt_dependency);
    card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function updatePromptMeter(percent) {
    promptBar.style.width = `${percent}%`;
    promptValue.textContent = `${percent}%`;
  }
});