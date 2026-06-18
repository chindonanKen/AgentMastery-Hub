/**
 * Week 1 Summary — persistent Key Takeaways checklist
 */

const STORAGE_KEY = 'agentmastery-week1-takeaways';

document.addEventListener('DOMContentLoaded', () => {
  const checkboxes = document.querySelectorAll('.takeaway-checkbox');
  const progress = document.getElementById('takeaway-progress');
  if (!checkboxes.length) return;

  const saved = loadSaved();

  checkboxes.forEach((cb) => {
    if (saved[cb.dataset.id]) cb.checked = true;
    cb.addEventListener('change', persist);
  });

  updateProgress();

  function loadSaved() {
    try {
      return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
    } catch {
      return {};
    }
  }

  function persist() {
    const state = {};
    checkboxes.forEach((cb) => {
      if (cb.checked) state[cb.dataset.id] = true;
    });
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    updateProgress();
  }

  function updateProgress() {
    const done = [...checkboxes].filter((cb) => cb.checked).length;
    if (progress) progress.textContent = `${done} / ${checkboxes.length}`;
  }
});