(() => {
  const root = document.body;
  const themeBtn = document.getElementById("themeBtn");
  const savedTheme = localStorage.getItem("kombatzone-theme");
  if (savedTheme === "light") root.classList.add("light");
  themeBtn?.addEventListener("click", () => {
    root.classList.toggle("light");
    localStorage.setItem(
      "kombatzone-theme",
      root.classList.contains("light") ? "light" : "dark",
    );
  });
  const menuBtn = document.getElementById("menuBtn");
  const nav = document.getElementById("siteNav");
  menuBtn?.addEventListener("click", () => nav?.classList.toggle("open"));
  nav
    ?.querySelectorAll("a")
    .forEach((link) =>
      link.addEventListener("click", () => nav.classList.remove("open")),
    );

  const fighterSearch = document.getElementById("fighterSearch");
  fighterSearch?.addEventListener("input", (e) => {
    const query = e.target.value.trim().toLowerCase();
    document.querySelectorAll(".new-fighter").forEach((card) => {
      card.hidden = query && !card.dataset.fighter.includes(query);
    });
  });

  const postSearch = document.getElementById("postSearch");
  const realmFilter = document.getElementById("realmFilter");
  const filterPosts = () => {
    const query = (postSearch?.value || "").trim().toLowerCase();
    const realm = realmFilter?.value || "Todos";
    document.querySelectorAll(".new-post-card").forEach((card) => {
      const matchesText = !query || (card.dataset.search || "").includes(query);
      const matchesRealm = realm === "Todos" || card.dataset.realm === realm;
      card.hidden = !(matchesText && matchesRealm);
    });
  };
  postSearch?.addEventListener("input", filterPosts);
  realmFilter?.addEventListener("change", filterPosts);
})();

function sharePost(button) {
  const card = button.closest(".new-post-card");
  const text =
    card?.querySelector(".post-copy")?.innerText ||
    "Confira esta publicação na Kombat Zone";
  if (navigator.share)
    navigator.share({ title: "Kombat Zone", text, url: window.location.href });
  else if (navigator.clipboard) {
    navigator.clipboard.writeText(window.location.href).then(() => {
      const old = button.innerHTML;
      button.innerHTML = "✓ <span>LINK COPIADO</span>";
      setTimeout(() => {
        button.innerHTML = old;
      }, 1800);
    });
  }
}

async function socialRequest(url) {
  const response = await fetch(url, {
    method: "POST",
    headers: {
      "X-Requested-With": "XMLHttpRequest",
      Accept: "application/json",
    },
    credentials: "same-origin",
  });
  const data = await response.json().catch(() => ({}));
  if (response.status === 401 && data.login) window.location.href = data.login;
  if (!response.ok)
    throw new Error(data.error || "Não foi possível atualizar a publicação.");
  return data;
}

document.addEventListener("submit", async (event) => {
  const form = event.target.closest(".like-form");
  if (!form) return;
  event.preventDefault();
  const button = form.querySelector("button");
  try {
    const data = await socialRequest(form.action);
    button.classList.toggle("liked", data.liked);
    button.querySelector("b").textContent = data.total;
    button.querySelector("span").textContent = data.liked
      ? "CURTIDO"
      : "CURTIR";
  } catch (error) {
    window.alert(error.message);
  }
});

document.addEventListener("click", async (event) => {
  const button = event.target.closest(".repost-button");
  if (!button) return;
  try {
    const data = await socialRequest(`/repostar/${button.dataset.postId}`);
    button.classList.toggle("liked", data.reposted);
    button.querySelector("b").textContent = data.total;
    button.querySelector("span").textContent = data.reposted
      ? "REPOSTADO"
      : "REPOSTAR";
  } catch (error) {
    window.alert(error.message);
  }
});
