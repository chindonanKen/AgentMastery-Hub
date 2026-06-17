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