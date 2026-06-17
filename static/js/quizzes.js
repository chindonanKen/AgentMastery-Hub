/**
 * Knowledge Checks — instant feedback with fun agent reactions
 */

document.addEventListener('DOMContentLoaded', () => {
  const container = document.getElementById('quiz-container');
  const scoreEl = document.getElementById('quiz-score');
  const streakEl = document.getElementById('quiz-streak');
  const completeEl = document.getElementById('quiz-complete');
  const completeMsg = document.getElementById('complete-msg');
  const resetBtn = document.getElementById('reset-quiz');

  let answered = 0;
  let correct = 0;
  let streak = 0;
  const total = document.querySelectorAll('.quiz-question').length;

  container?.addEventListener('click', async (e) => {
    const option = e.target.closest('.quiz-option');
    if (!option || option.classList.contains('disabled')) return;

    const questionEl = option.closest('.quiz-question');
    const questionId = questionEl.dataset.questionId;
    const answerIndex = parseInt(option.dataset.index, 10);
    const feedbackEl = questionEl.querySelector('.quiz-feedback');

    questionEl.querySelectorAll('.quiz-option').forEach((o) => o.classList.add('disabled'));

    try {
      const result = await apiPost('/api/quiz/check', { question_id: questionId, answer_index: answerIndex });

      option.classList.add(result.correct ? 'correct' : 'incorrect');

      if (!result.correct) {
        streak = 0;
        const correctOpt = questionEl.querySelector(`[data-index="${result.correct_index}"]`);
        correctOpt?.classList.add('correct');
      } else {
        streak++;
      }

      feedbackEl.classList.remove('hidden');
      feedbackEl.className = `quiz-feedback mt-4 p-4 rounded-lg text-sm ${result.correct ? 'fun-correct' : 'fun-wrong'}`;
      feedbackEl.innerHTML = `
        <p class="font-semibold mb-2">${escapeHtml(result.fun_feedback)}</p>
        <p class="text-slate-600 dark:text-slate-400">${escapeHtml(result.explanation)}</p>
      `;

      answered++;
      if (result.correct) correct++;
      updateScore();

      if (answered === total) showComplete();
    } catch (err) {
      feedbackEl.classList.remove('hidden');
      feedbackEl.textContent = err.message;
    }
  });

  resetBtn?.addEventListener('click', () => {
    document.querySelectorAll('.quiz-question').forEach((q) => {
      q.querySelectorAll('.quiz-option').forEach((o) => {
        o.classList.remove('correct', 'incorrect', 'disabled');
      });
      const fb = q.querySelector('.quiz-feedback');
      fb.classList.add('hidden');
      fb.innerHTML = '';
    });
    answered = 0;
    correct = 0;
    streak = 0;
    scoreEl.classList.add('hidden');
    streakEl.classList.add('hidden');
    completeEl.classList.add('hidden');
  });

  function updateScore() {
    scoreEl.classList.remove('hidden');
    scoreEl.textContent = `Score: ${correct} / ${answered} (${total} total)`;
    if (streak >= 2) {
      streakEl.classList.remove('hidden');
      streakEl.textContent = `🔥 ${streak} in a row!`;
    } else {
      streakEl.classList.add('hidden');
    }
  }

  function showComplete() {
    completeEl.classList.remove('hidden');
    const pct = Math.round((correct / total) * 100);
    let msg = '';
    if (pct === 100) msg = 'Perfect score! Ready to consult clients on agentic AI.';
    else if (pct >= 75) msg = `Strong work — ${pct}%! A few gaps to review with Grok.`;
    else if (pct >= 50) msg = `${pct}% — good start. Revisit the Loop Explorer and Reflection Demo.`;
    else msg = `${pct}% — keep going! Agents learn by looping; so do you.`;
    completeMsg.textContent = msg;
    completeEl.scrollIntoView({ behavior: 'smooth' });
  }
});