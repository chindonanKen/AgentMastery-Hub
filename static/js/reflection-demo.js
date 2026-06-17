/**
 * Reflection & Self-Improvement Demo — frontend logic
 */

document.addEventListener('DOMContentLoaded', () => {
  const taskInput = document.getElementById('task-input');
  const sectorSelect = document.getElementById('sector-select');
  const runBtn = document.getElementById('run-reflection');
  const output = document.getElementById('reflection-output');
  const promptMeter = document.getElementById('prompt-meter');
  const promptBar = document.getElementById('prompt-bar');
  const promptValue = document.getElementById('prompt-value');

  // Preset buttons
  document.querySelectorAll('.preset-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      taskInput.value = btn.dataset.task;
      sectorSelect.value = btn.dataset.sector;
    });
  });

  runBtn?.addEventListener('click', async () => {
    const task = taskInput.value.trim();
    if (!task) {
      alert('Please enter a task description.');
      return;
    }

    runBtn.disabled = true;
    runBtn.textContent = 'Running...';
    output.innerHTML = '<div class="card text-center py-8 text-slate-500">Simulating reflection iterations...</div>';

    try {
      const data = await apiPost('/api/reflection/run', {
        task,
        sector: sectorSelect.value,
      });
      renderResults(data);
    } catch (err) {
      // Escape error text — task input can flow back through API error messages
      output.innerHTML = `<div class="card text-red-500">${escapeHtml(err.message)}</div>`;
    } finally {
      runBtn.disabled = false;
      runBtn.textContent = 'Run Reflection Loop';
    }
  });

  function renderResults(data) {
    promptMeter.classList.remove('hidden');
    updatePromptMeter(data.initial_prompt_dependency);

    let html = `
      <div class="card border-orange-300 dark:border-orange-700">
        <div class="flex justify-between items-center mb-2">
          <h3 class="font-semibold">Initial Output <span class="text-xs font-normal text-slate-500">(high prompt dependency)</span></h3>
          <span class="text-xs px-2 py-1 rounded bg-orange-500/20 text-orange-600">${data.initial_prompt_dependency}% prompt</span>
        </div>
        <div class="output-panel">${escapeHtml(data.initial_output)}</div>
      </div>`;

    data.iterations.forEach((iter) => {
      html += `
        <div class="card">
          <div class="flex justify-between items-center mb-2">
            <h3 class="font-semibold">Reflection ${iter.iteration}: ${escapeHtml(iter.focus)}</h3>
            <span class="text-xs px-2 py-1 rounded bg-brand-500/20 text-brand-600">${iter.prompt_tokens_needed}% prompt</span>
          </div>
          <p class="text-sm text-slate-600 dark:text-slate-400 mb-3 italic">"${escapeHtml(iter.critique)}"</p>
          <ul class="text-xs text-slate-500 mb-3 space-y-1">
            ${iter.changes.map((c) => `<li>✓ ${escapeHtml(c)}</li>`).join('')}
          </ul>
          <div class="output-panel">${escapeHtml(iter.improved_output)}</div>
        </div>`;
      updatePromptMeter(iter.prompt_tokens_needed);
    });

    html += `
      <div class="card border-green-400 dark:border-green-700 bg-green-500/5">
        <div class="flex justify-between items-center mb-2">
          <h3 class="font-semibold text-green-700 dark:text-green-400">Final Output</h3>
          <span class="text-xs px-2 py-1 rounded bg-green-500/20 text-green-600">${data.final_prompt_dependency}% prompt</span>
        </div>
        <div class="output-panel">${escapeHtml(data.final_output)}</div>
        <p class="mt-4 text-sm text-slate-600 dark:text-slate-400">${escapeHtml(data.lesson)}</p>
      </div>`;

    output.innerHTML = html;
    updatePromptMeter(data.final_prompt_dependency);
  }

  function updatePromptMeter(percent) {
    promptBar.style.width = `${percent}%`;
    promptValue.textContent = `${percent}%`;
  }

});