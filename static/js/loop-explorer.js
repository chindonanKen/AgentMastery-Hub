/**
 * Agent Loop Explorer — interactive diagram logic
 */

document.addEventListener('DOMContentLoaded', () => {
  const output = document.getElementById('loop-output');
  const stepBtns = document.querySelectorAll('.loop-step-btn');
  const sectorBtns = document.querySelectorAll('.sector-btn');
  const runFullBtn = document.getElementById('run-full-loop');
  const resetBtn = document.getElementById('reset-loop');

  let currentSector = 'hospitality';
  const steps = ['perceive', 'plan', 'act', 'reflect', 'improve'];

  // Sector selection
  sectorBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      sectorBtns.forEach((b) => b.classList.remove('active-sector'));
      btn.classList.add('active-sector');
      currentSector = btn.dataset.sector;
    });
  });

  // Single step click
  stepBtns.forEach((btn) => {
    btn.addEventListener('click', () => simulateStep(btn.dataset.step));
  });

  runFullBtn?.addEventListener('click', runFullLoop);
  resetBtn?.addEventListener('click', resetLoop);

  async function simulateStep(step) {
    highlightStep(step);
    output.innerHTML = '<p class="text-center text-slate-500 py-8">Simulating...</p>';

    try {
      const data = await apiPost('/api/loop/simulate', {
        step,
        context: { sector: currentSector },
      });
      renderOutput(data);
    } catch (err) {
      output.innerHTML = `<p class="text-red-500 text-center">${escapeHtml(err.message)}</p>`;
    }
  }

  async function runFullLoop() {
    resetLoop();
    for (const step of steps) {
      await simulateStep(step);
      markCompleted(step);
      await delay(600);
    }
  }

  function highlightStep(step) {
    stepBtns.forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.step === step);
    });
  }

  function markCompleted(step) {
    stepBtns.forEach((btn) => {
      if (btn.dataset.step === step) {
        btn.classList.add('completed');
        btn.classList.remove('active');
      }
    });
  }

  function resetLoop() {
    stepBtns.forEach((btn) => {
      btn.classList.remove('active', 'completed');
    });
    output.innerHTML =
      '<p class="text-slate-500 dark:text-slate-400 text-center py-8">Click a loop step or run the full loop to see the simulation.</p>';
  }

  function renderOutput(data) {
    // Escape all API-sourced strings — keeps pattern consistent with reflection demo
    const tools = data.tools_used?.length
      ? `<p class="text-sm mt-3"><strong>Tools:</strong> ${escapeHtml(data.tools_used.join(', '))}</p>`
      : '';
    const memory = data.memory_update
      ? `<div class="mt-3 p-3 bg-green-500/10 rounded-lg text-sm border-l-4 border-green-500"><strong>Memory update:</strong> ${escapeHtml(data.memory_update)}</div>`
      : '';

    output.innerHTML = `
      <div class="animate-fade">
        <div class="flex items-center gap-2 mb-4">
          <span class="text-2xl">${stepIcon(data.step)}</span>
          <h3 class="text-xl font-bold">${escapeHtml(data.title)}</h3>
          <span class="text-xs px-2 py-1 rounded bg-slate-200 dark:bg-slate-700">${escapeHtml(data.sector)}</span>
        </div>
        <p class="text-slate-700 dark:text-slate-300 leading-relaxed">${escapeHtml(data.narrative)}</p>
        ${tools}
        <ul class="mt-4 space-y-2">
          ${(data.insights || []).map((i) => `<li class="text-sm flex gap-2"><span class="text-brand-500">💡</span>${escapeHtml(i)}</li>`).join('')}
        </ul>
        ${memory}
        ${data.next_step && !data.loop_complete ? `<p class="mt-4 text-sm text-slate-500">Next: <strong>${escapeHtml(data.next_step)}</strong></p>` : ''}
        ${data.loop_complete ? '<p class="mt-4 text-green-600 dark:text-green-400 font-medium">✓ Loop complete — memory updated for next run.</p>' : ''}
      </div>`;
  }

  function stepIcon(step) {
    return { perceive: '👁️', plan: '🗺️', act: '⚡', reflect: '🪞', improve: '📈' }[step] || '🔄';
  }

  function delay(ms) {
    return new Promise((r) => setTimeout(r, ms));
  }
});