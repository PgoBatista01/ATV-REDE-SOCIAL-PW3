(() => {
  const data = window.kombatChallenge;
  const button = document.getElementById('challengeButton');
  const question = document.getElementById('challengeQuestion');
  const result = document.getElementById('challengeResult');
  if (!data || !button || !question || !result) return;
  let index = -1;
  button.addEventListener('click', () => {
    index = (index + 1) % data.curiosidades.length;
    question.textContent = `Desafio ${index + 1}: qual detalhe você lembrava sobre ${data.nome}? Leia a pista abaixo.`;
    result.textContent = data.curiosidades[index];
    button.textContent = index === data.curiosidades.length - 1 ? 'RECOMEÇAR' : 'PRÓXIMA PISTA';
  });
})();
