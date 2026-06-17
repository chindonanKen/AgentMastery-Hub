/**
 * Architecture Overview — interactive component explorer
 */

document.addEventListener('DOMContentLoaded', () => {
  const dataEl = document.getElementById('arch-data');
  const detail = document.getElementById('arch-detail');
  const buttons = document.querySelectorAll('.arch-component-btn');

  if (!dataEl || !detail) return;

  const data = JSON.parse(dataEl.textContent);
  const components = data.components;

  buttons.forEach((btn) => {
    btn.addEventListener('click', () => {
      buttons.forEach((b) => b.classList.remove('selected'));
      btn.classList.add('selected');

      const comp = components.find((c) => c.id === btn.dataset.componentId);
      if (comp) renderDetail(comp);
    });
  });

  // Auto-select first component
  if (buttons.length) {
    buttons[0].click();
  }

  function renderDetail(comp) {
    detail.innerHTML = `
      <div class="flex items-start gap-4">
        <span class="text-5xl">${comp.icon}</span>
        <div class="flex-1">
          <h2 class="text-2xl font-bold mb-2">${comp.name}</h2>
          <p class="text-slate-600 dark:text-slate-400 mb-4">${comp.details}</p>
          <div>
            <p class="text-sm font-semibold uppercase tracking-wide text-slate-500 mb-2">Layers / aspects</p>
            <div class="flex flex-wrap gap-2">
              ${comp.layers.map((l) => `<span class="text-sm px-3 py-1 rounded-full bg-brand-500/10 text-brand-600 dark:text-brand-400 border border-brand-500/20">${l}</span>`).join('')}
            </div>
          </div>
        </div>
      </div>`;
  }
});