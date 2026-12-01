(() => {
  const data = window.kombatChallenge;
  const button = document.getElementById("challengeButton");
  const question = document.getElementById("challengeQuestion");
  const result = document.getElementById("challengeResult");
  if (data && button && question && result) {
    let index = -1;
    button.addEventListener("click", () => {
      index = (index + 1) % data.curiosidades.length;
      question.textContent = `Desafio ${index + 1}: qual detalhe você lembrava sobre ${data.nome}? Leia a pista abaixo.`;
      result.textContent = data.curiosidades[index];
      button.innerHTML = `${index === data.curiosidades.length - 1 ? "RECOMEÇAR" : "PRÓXIMA PISTA"} <span>→</span>`;
    });
  }

  document.addEventListener("click", (event) => {
    const jump = event.target.closest(".profile-post .comment-jump");
    if (jump) {
      jump
        .closest(".profile-post")
        ?.querySelector(".profile-comment-form input")
        ?.focus();
    }
    const share = event.target.closest(".profile-share-button");
    if (share) shareProfilePost(share);
  });

  document.addEventListener("submit", async (event) => {
    const form = event.target.closest(".profile-comment-form");
    if (!form) return;
    event.preventDefault();
    const post = form.closest(".profile-post");
    const button = form.querySelector("button");
    button.disabled = true;
    try {
      const response = await fetch(form.action, {
        method: "POST",
        body: new FormData(form),
        headers: {
          "X-Requested-With": "XMLHttpRequest",
          Accept: "application/json",
        },
        credentials: "same-origin",
      });
      const data = await response.json().catch(() => ({}));
      if (response.status === 401 && data.login) {
        window.location.href = data.login;
        return;
      }
      if (!response.ok)
        throw new Error(data.error || "Não foi possível enviar o comentário.");
      let list = post.querySelector("[data-comment-list]");
      if (!list) {
        list = document.createElement("div");
        list.className = "profile-post-comments";
        list.dataset.commentList = "";
        form.before(list);
      }
      const item = document.createElement("span");
      const author = document.createElement("b");
      author.textContent = data.author || "Você";
      item.append(author, ` ${data.text}`);
      list.appendChild(item);
      const count = post.querySelector(".comment-jump b");
      if (count) count.textContent = data.total;
      form.reset();
    } catch (error) {
      window.alert(error.message);
    } finally {
      button.disabled = false;
    }
  });
})();

async function shareProfilePost(button) {
  const post = button.closest(".profile-post");
  const name =
    post?.querySelector(".post-author-copy strong")?.textContent ||
    "Kombat Zone";
  const text =
    post?.querySelector(".post-caption")?.textContent?.trim() ||
    `Publicação de ${name}`;
  try {
    if (navigator.share)
      await navigator.share({
        title: `Kombat Zone · ${name}`,
        text,
        url: window.location.href,
      });
    else if (navigator.clipboard) {
      await navigator.clipboard.writeText(window.location.href);
      const original = button.innerHTML;
      button.innerHTML =
        '<span class="action-symbol">✓</span><span>LINK COPIADO</span>';
      setTimeout(() => {
        button.innerHTML = original;
      }, 1800);
    }
  } catch (_) {
    /* O usuário pode cancelar o compartilhamento nativo. */
  }
}
