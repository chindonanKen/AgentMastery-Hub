/**
 * Global UI helpers for AgentMastery Hub
 */

document.addEventListener('DOMContentLoaded', () => {
  // Mobile navigation toggle
  const menuBtn = document.getElementById('mobile-menu-btn');
  const mobileMenu = document.getElementById('mobile-menu');

  if (menuBtn && mobileMenu) {
    menuBtn.addEventListener('click', () => {
      mobileMenu.classList.toggle('hidden');
    });
  }
});

/**
 * Escape text before inserting into innerHTML (prevents XSS from user/API content).
 * Always use this when building HTML strings from dynamic data.
 */
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text ?? '';
  return div.innerHTML;
}

/**
 * Shared fetch helper for API calls
 */
async function apiPost(url, body) {
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.error || `Request failed: ${res.status}`);
  }
  return res.json();
}

/** Animate thinking lines one-by-one into a container element. */
async function animateThinking(container, lines, delayMs = 400) {
  container.innerHTML = '';
  for (let i = 0; i < lines.length; i++) {
    const line = document.createElement('div');
    line.className = 'thinking-line';
    line.style.animationDelay = '0ms';
    line.textContent = lines[i];
    container.appendChild(line);
    await delay(delayMs);
  }
}

function delay(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

/** Render short-term + long-term memory panel HTML snippet. */
function renderMemoryHtml(memory) {
  if (!memory) return '';
  const stm = memory.short_term || {};
  const stmLines = Object.entries(stm).map(([k, v]) =>
    `<div class="memory-line"><span class="memory-key">${escapeHtml(k)}:</span> ${escapeHtml(String(v))}</div>`
  ).join('');
  const ltmReads = (memory.long_term_reads || []).map((r) =>
    `<div class="memory-line memory-read">📖 ${escapeHtml(r)}</div>`
  ).join('');
  const ltmWrites = (memory.long_term_writes || []).map((w) =>
    `<div class="memory-line memory-write">💾 ${escapeHtml(w)}</div>`
  ).join('');
  return { stm: stmLines, ltm: ltmReads + ltmWrites, reuse: memory.reuse_note };
}

/** Render tool call cards. */
function renderToolCallsHtml(toolCalls) {
  if (!toolCalls?.length) return '';
  return `
    <div class="tool-calls-panel mt-3">
      <p class="text-xs font-semibold text-slate-500 mb-2">🔧 Tool calls</p>
      ${toolCalls.map((t) => `
        <div class="tool-call-card">
          <div class="flex justify-between items-center">
            <span class="font-medium text-sm">${escapeHtml(t.label)}</span>
            <span class="tool-status tool-status-${t.status || 'success'}">${escapeHtml(t.status || 'ok')}</span>
          </div>
          <code class="text-xs text-slate-500 block mt-1">${escapeHtml(t.call)}</code>
          <p class="text-xs mt-1 text-green-600 dark:text-green-400">→ ${escapeHtml(t.result)}</p>
        </div>
      `).join('')}
    </div>`;
}

/** Agent Sensei coaching box. */
function renderSenseiHtml(text) {
  if (!text) return '';
  return `<div class="sensei-box mt-3">${escapeHtml(text)}</div>`;
}

/** Main Sensei line + optional bonus whisper. */
function renderSenseiBlock(sensei, senseiBonus) {
  let html = renderSenseiHtml(sensei);
  if (senseiBonus) {
    html += `<div class="sensei-bonus">${escapeHtml(senseiBonus)}</div>`;
  }
  return html;
}