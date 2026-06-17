/**
 * Knowledge Checks — interactive quiz with API feedback
 */

document.addEventListener('DOMContentLoaded', () => {
  const container = document.getElementById('quiz-container');
  const scoreEl = document.getElementById('quiz-score');
  const resetBtn = document.getElementById('reset-quiz');

  let answered = 0;
  let correct = 0;
  const total = document.querySelectorAll('.quiz-question').length;

  container?.addEventListener('click', async (e) => {
    const option = e.target.closest('.quiz-option');
    if (!option || option.classList.contains('disabled')) return;

    const questionEl = option.closest('.quiz-question');
    const questionId = questionEl.dataset.questionId;
    const answerIndex = parseInt(option.dataset.index, 10);
    const feedbackEl = questionEl.querySelector('.quiz-feedback');

    // Disable all options in this question
    questionEl.querySelectorAll('.quiz-option').forEach((o) => o.classList.add('disabled'));

    try {
      const result = await apiPost('/api/quiz/check', { question_id: questionId, answer_index: answerIndex });

      option.classList.add(result.correct ? 'correct' : 'incorrect');

      if (!result.correct) {
        const correctOpt = questionEl.querySelector(`[data-index="${result.correct_index}"]`);
        correctOpt?.classList.add('correct');
      }

      feedbackEl.classList.remove('hidden');
      feedbackEl.classList.add(result.correct ? 'bg-green-500/10 text-green-700 dark:text-green-400' : 'bg-red-500/10 text-red-700 dark:text-red-400');
      feedbackEl.textContent = result.explanation;

      answered++;
      if (result.correct) correct++;
      updateScore();
    } catch (err) {
      feedbackEl.classList.remove('hidden');
      feedbackEl.textContent = err.message; // textContent is safe — no HTML parsing
    }
  });

  resetBtn?.addEventListener('click', () => {
    document.querySelectorAll('.quiz-question').forEach((q) => {
      q.querySelectorAll('.quiz-option').forEach((o) => {
        o.classList.remove('correct', 'incorrect', 'disabled');
      });
      const fb = q.querySelector('.quiz-feedback');
      fb.classList.add('hidden');
      fb.textContent = '';
      fb.className = 'quiz-feedback hidden mt-4 p-4 rounded-lg text-sm';
    });
    answered = 0;
    correct = 0;
    scoreEl.classList.add('hidden');
  });

  function updateScore() {
    scoreEl.classList.remove('hidden');
    scoreEl.textContent = `Score: ${correct} / ${answered} answered (${total} total)`;
  }
});