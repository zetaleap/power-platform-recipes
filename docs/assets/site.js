(() => {
  // search + category filter
  const q = document.getElementById("q");
  const grid = document.getElementById("grid");
  if (grid) {
    const cards = [...grid.querySelectorAll(".card")];
    const chips = [...document.querySelectorAll(".chip")];
    const empty = document.getElementById("empty");
    let cat = "all";
    const apply = () => {
      const term = (q.value || "").trim().toLowerCase();
      let shown = 0;
      cards.forEach(c => {
        const ok = (cat === "all" || c.dataset.cat === cat) && (!term || term.split(/\s+/).every(t => c.dataset.q.includes(t)));
        c.hidden = !ok;
        if (ok) shown++;
      });
      empty.hidden = shown > 0;
    };
    q.addEventListener("input", apply);
    chips.forEach(ch => ch.addEventListener("click", () => {
      chips.forEach(x => x.classList.toggle("on", x === ch));
      cat = ch.dataset.cat;
      apply();
    }));
  }

  // code: light highlighting + copy button
  const hl = (s, lang) => {
    s = s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    if (lang === "json") {
      return s.replace(/("(?:[^"\\]|\\.)*")(\s*:)?|\b(true|false|null)\b|(-?\d+(?:\.\d+)?)/g,
        (m, str, colon, kw, num) => str ? (colon ? `<span class="tk-key">${str}</span>${colon}` : `<span class="tk-str">${str}</span>`)
          : kw ? `<span class="tk-fn">${kw}</span>` : `<span class="tk-num">${num}</span>`);
    }
    if (lang === "powerapps" || lang === "text") {
      return s.replace(/("(?:[^"]|"")*"|'[^']*')|\b([A-Z][A-Za-z]+)(?=\()|\b(\d+(?:\.\d+)?)\b/g,
        (m, str, fn, num) => str ? `<span class="tk-str">${str}</span>` : fn ? `<span class="tk-fn">${fn}</span>` : `<span class="tk-num">${num}</span>`);
    }
    return s;
  };
  document.querySelectorAll(".prose pre").forEach(pre => {
    const code = pre.querySelector("code");
    const raw = code.textContent;
    code.innerHTML = hl(raw, pre.dataset.lang);
    const b = document.createElement("button");
    b.className = "copy"; b.type = "button"; b.textContent = "Copy";
    b.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(raw); b.textContent = "Copied"; b.classList.add("ok"); }
      catch { b.textContent = "Select & copy"; }
      setTimeout(() => { b.textContent = "Copy"; b.classList.remove("ok"); }, 1600);
    });
    pre.appendChild(b);
  });

  // TOC highlight
  const links = [...document.querySelectorAll(".toc a")];
  if (links.length && "IntersectionObserver" in window) {
    const map = new Map(links.map(a => [a.getAttribute("href").slice(1), a]));
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { links.forEach(a => a.classList.remove("on")); map.get(e.target.id)?.classList.add("on"); }
    }), { rootMargin: "-20% 0px -70% 0px" });
    map.forEach((_, id) => { const el = document.getElementById(id); if (el) io.observe(el); });
  }
})();
