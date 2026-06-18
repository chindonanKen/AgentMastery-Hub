/**
 * Agent Loop Explorer — guided step-by-step simulation with thinking traces
 */

document.addEventListener('DOMContentLoaded', () => {
  const output = document.getElementById('loop-output');
  const stepBtns = document.querySelectorAll('.loop-step-btn');
  const connectors = document.querySelectorAll('.loop-connector');
  const sectorBtns = document.querySelectorAll('.sector-btn');
  const customTask = document.getElementById('custom-task');
  const runFullBtn = document.getElementById('run-full-loop');
  const guidedBtn = document.getElementById('guided-mode');
  const nextStepBtn = document.getElementById('next-step-btn');
  const resetBtn = document.getElementById('reset-loop');
  const progressBar = document.getElementById('loop-progress-bar');
  const progressLabel = document.getElementById('loop-progress-label');
  const progressPct = document.getElementById('loop-progress-pct');
  const agentBadge = document.getElementById('agent-badge-loop');

  const steps = ['perceive', 'plan', 'act', 'reflect', 'improve'];
  let currentSector = 'hospitality';
  let guidedActive = false;
  let currentStepIndex = -1;
  let lastData = null;

  sectorBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      sectorBtns.forEach((b) => b.classList.remove('active-sector'));
      btn.classList.add('active-sector');
      currentSector = btn.dataset.sector;
      resetLoop();
    });
  });

  stepBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      guidedActive = false;
      nextStepBtn.classList.add('hidden');
      simulateStep(btn.dataset.step);
    });
  });

  guidedBtn?.addEventListener('click', startGuided);
  nextStepBtn?.addEventListener('click', advanceGuided);
  runFullBtn?.addEventListener('click', runFullLoop);
  resetBtn?.addEventListener('click', resetLoop);

  function startGuided() {
    resetLoop();
    guidedActive = true;
    currentStepIndex = 0;
    nextStepBtn.classList.remove('hidden');
    simulateStep(steps[0]);
  }

  function advanceGuided() {
    if (!lastData || lastData.loop_complete) {
      guidedActive = false;
      nextStepBtn.classList.add('hidden');
      return;
    }
    const next = lastData.next_step;
    if (next) {
      currentStepIndex = steps.indexOf(next);
      simulateStep(next);
    }
  }

  async function simulateStep(step) {
    highlightStep(step);
    output.innerHTML = '<p class="text-center text-slate-500 py-8">Agent thinking...</p>';

    try {
      const data = await apiPost('/api/loop/simulate', {
        step,
        context: {
          sector: currentSector,
          custom_task: customTask?.value.trim() || null,
        },
      });
      lastData = data;
      await renderOutput(data);
      markCompleted(step);
      updateProgress(data);
      pulseNextStep(data);
    } catch (err) {
      output.innerHTML = `<p class="text-red-500 text-center">${escapeHtml(err.message)}</p>`;
    }
  }

  async function runFullLoop() {
    resetLoop();
    guidedActive = false;
    nextStepBtn.classList.add('hidden');
    for (const step of steps) {
      await simulateStep(step);
      await delay(800);
    }
  }

  async function renderOutput(data) {
    agentBadge.classList.remove('hidden');
    agentBadge.innerHTML = `${data.agent.emoji} <span>${escapeHtml(data.agent.name)}</span> <span class="text-slate-500 font-normal">— ${escapeHtml(data.sector)}</span>`;

    output.innerHTML = `
      <div class="animate-fade">
        <div class="flex items-center gap-2 mb-4">
          <span class="text-2xl">${stepIcon(data.step)}</span>
          <h3 class="text-xl font-bold">${escapeHtml(data.title)}</h3>
        </div>
        <div class="thinking-panel mb-4">
          <p class="text-xs font-semibold text-slate-500 mb-2">Agent thinking...</p>
          <div id="loop-thinking"></div>
        </div>
        <div id="loop-body" class="hidden">
          <p class="text-slate-700 dark:text-slate-300 leading-relaxed mb-3">${escapeHtml(data.narrative)}</p>
          <div id="loop-extra"></div>
          <div class="agent-quip mt-4">${escapeHtml(data.agent_quip)}</div>
        </div>
      </div>
    `;

    await animateThinking(document.getElementById('loop-thinking'), data.thinking, 300);

    const body = document.getElementById('loop-body');
    body.classList.remove('hidden');

    const extra = document.getElementById('loop-extra');
    let extraHtml = '';

    if (data.memory) {
      const mem = renderMemoryHtml(data.memory);
      extraHtml += `
        <div class="memory-inline-panel mb-3">
          <p class="text-xs font-semibold text-slate-500 mb-2">🧠 Memory this step</p>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <div class="memory-box"><span class="font-medium">STM</span>${mem.stm}</div>
            <div class="memory-box"><span class="font-medium">LTM</span>${mem.ltm}</div>
          </div>
        </div>`;
    }

    extraHtml += renderToolCallsHtml(data.tool_calls);

    extraHtml += `<ul class="mt-3 space-y-2">${(data.insights || []).map((i) =>
      `<li class="text-sm flex gap-2"><span class="text-brand-500">💡</span>${escapeHtml(i)}</li>`
    ).join('')}</ul>`;

    extraHtml += renderSenseiBlock(data.sensei, data.sensei_bonus);

    if (data.memory_update) {
      extraHtml += `<div class="mt-3 p-3 bg-green-500/10 rounded-lg text-sm border-l-4 border-green-500"><strong>LTM write:</strong> ${escapeHtml(data.memory_update)}</div>`;
    }
    if (!data.loop_complete) {
      extraHtml += `<p class="mt-4 text-sm text-brand-500">→ Next: <strong>${escapeHtml(data.next_step_label)}</strong></p>`;
    } else {
      extraHtml += `<p class="mt-4 text-green-600 dark:text-green-400 font-medium">✓ Loop complete — agent memory updated!</p>`;
      nextStepBtn.classList.add('hidden');
      guidedActive = false;
    }
    extra.innerHTML = extraHtml;
  }

  function highlightStep(step) {
    stepBtns.forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.step === step);
      btn.classList.remove('pulse-hint');
    });
  }

  function pulseNextStep(data) {
    if (data.loop_complete || !guidedActive) return;
    const nextBtn = document.querySelector(`[data-step="${data.next_step}"]`);
    nextBtn?.classList.add('pulse-hint');
  }

  function markCompleted(step) {
    const idx = steps.indexOf(step);
    stepBtns.forEach((btn, i) => {
      if (i <= idx) btn.classList.add('completed');
      if (btn.dataset.step === step) btn.classList.remove('active');
    });
    connectors.forEach((c, i) => {
      if (i < idx) c.classList.add('filled');
    });
  }

  function updateProgress(data) {
    progressBar.style.width = `${data.progress_pct}%`;
    progressLabel.textContent = `Step ${data.step_index + 1} of ${data.total_steps} — ${data.title}`;
    progressPct.textContent = `${data.progress_pct}%`;
  }

  function resetLoop() {
    stepBtns.forEach((btn) => btn.classList.remove('active', 'completed', 'pulse-hint'));
    connectors.forEach((c) => c.classList.remove('filled'));
    progressBar.style.width = '0%';
    progressLabel.textContent = 'Step 0 of 5';
    progressPct.textContent = '0%';
    agentBadge.classList.add('hidden');
    nextStepBtn.classList.add('hidden');
    guidedActive = false;
    currentStepIndex = -1;
    lastData = null;
    output.innerHTML = '<p class="text-slate-500 dark:text-slate-400 text-center py-8">Click a step, start Guided Mode, or run the full loop.</p>';
  }

  function stepIcon(step) {
    return { perceive: '👁️', plan: '🗺️', act: '⚡', reflect: '🪞', improve: '📈' }[step] || '🔄';
  }
});