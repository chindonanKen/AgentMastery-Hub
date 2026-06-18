/**
 * RAG Demo — retrieve, augment, generate
 */

document.addEventListener('DOMContentLoaded', () => {
  const output = document.getElementById('rag-output');
  const runBtn = document.getElementById('run-rag');
  let selectedQuery = '';
  let selectedSector = 'hospitality';

  document.querySelectorAll('.scenario-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.scenario-btn').forEach((b) => b.classList.remove('active-sector'));
      btn.classList.add('active-sector');
      selectedQuery = btn.dataset.query;
      selectedSector = btn.dataset.sector;
    });
  });

  const first = document.querySelector('.scenario-btn');
  if (first) first.click();

  runBtn?.addEventListener('click', async () => {
    if (!selectedQuery) {
      alert('Pick a scenario first.');
      return;
    }
    runBtn.disabled = true;
    output.innerHTML = '<div class="card text-center py-8 text-slate-500">Retrieving knowledge...</div>';

    try {
      const data = await apiPost('/api/rag/run', {
        query: selectedQuery,
        sector: selectedSector,
      });
      await renderDemo(data);
    } catch (err) {
      output.innerHTML = `<div class="card text-red-500">${escapeHtml(err.message)}</div>`;
    } finally {
      runBtn.disabled = false;
    }
  });

  function renderChunks(chunks) {
    if (!chunks?.length) return '';
    return `
      <div class="rag-chunks mt-3">
        <p class="text-xs font-semibold text-slate-500 mb-2">Retrieved chunks</p>
        ${chunks.map((c) => `
          <div class="rag-chunk">
            <div class="flex justify-between text-xs mb-1">
              <code>${escapeHtml(c.source)}</code>
              <span class="text-brand-500">${Math.round(c.score * 100)}% match</span>
            </div>
            <p class="text-sm">${escapeHtml(c.chunk)}</p>
          </div>
        `).join('')}
      </div>
    `;
  }

  function renderContextPreview(lines) {
    if (!lines?.length) return '';
    return `
      <div class="rag-context mt-3 text-xs p-3 rounded-lg bg-slate-100 dark:bg-slate-900">
        <p class="font-semibold mb-2">Context injected</p>
        ${lines.map((l) => `<p class="mb-1">• ${escapeHtml(l)}</p>`).join('')}
      </div>
    `;
  }

  function renderCitations(citations) {
    if (!citations?.length) return '';
    return `<p class="text-xs text-slate-500 mt-2">Sources: ${citations.map((c) => `<code>${escapeHtml(c)}</code>`).join(', ')}</p>`;
  }

  async function renderDemo(data) {
    output.innerHTML = '';
    for (const phase of data.phases) {
      const card = document.createElement('div');
      card.className = 'card phase-card';
      card.innerHTML = `
        <h3 class="font-semibold mb-3">${escapeHtml(phase.label)}</h3>
        <div class="thinking-panel mb-3"><div class="thinking-container"></div></div>
        <div class="dynamic"></div>
      `;
      output.appendChild(card);

      await animateThinking(card.querySelector('.thinking-container'), phase.thinking, 280);

      let extra = '';
      if (phase.phase === 'retrieve') extra = renderChunks(phase.chunks);
      if (phase.phase === 'augment') extra = renderContextPreview(phase.context_preview);
      if (phase.phase === 'generate') {
        extra = `
          <div class="output-panel mb-2">${escapeHtml(phase.output)}</div>
          ${renderCitations(phase.citations)}
        `;
      }

      card.querySelector('.dynamic').innerHTML = `
        ${extra}
        ${renderSenseiBlock(phase.sensei, phase.sensei_bonus)}
      `;
      card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      await delay(350);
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