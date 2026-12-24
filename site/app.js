// Page-turning reader. BOOK comes from book.js, which scripts/build.py generates.
const $ = (id) => document.getElementById(id);
const { pages, parts } = BOOK;
const LAST = pages.length;
const single = matchMedia("(max-width: 820px), (max-aspect-ratio: 1/1)");
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const left = $("left"), right = $("right"), book = $("book");

let current = 0; // page number the reader asked for
let turning = null; // the running page turn, if any

// Two-page spreads, like the printed book: cover alone on the right, then 2-3, 4-5 ... and 150 alone on the left.
const spread = (n) => (single.matches ? [null, n] : n % 2 ? [n - 1 || null, n] : [n, n < LAST ? n + 1 : null]);
const partOf = (n) => parts.findLast((p) => p.page <= n && n <= p.end);
const el = (tag, props = {}, ...kids) => {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...kids);
  return node;
};

function fill(slot, n) {
  if (slot.dataset.page === String(n || "")) return;
  slot.dataset.page = n || "";
  if (!n) return slot.replaceChildren();
  const page = pages[n - 1];
  const links = page.links.map(([x, y, w, h, to]) => {
    const a = el("a", { className: "hot", href: "#" + to, ariaLabel: "Go to page " + to });
    a.style.cssText = `left:${x}%;top:${y}%;width:${w}%;height:${h}%`;
    return a;
  });
  slot.replaceChildren(el("img", { src: page.img, alt: page.alt, draggable: false }), ...links);
}

function preload(n) {
  if (!n || n < 1 || n > LAST) return Promise.resolve();
  const img = new Image();
  img.src = pages[n - 1].img;
  return img.decode().catch(() => {});
}

function chrome(n) {
  const [a, b] = spread(n);
  const part = partOf(n) || partOf(b || 0);
  document.documentElement.style.setProperty("--part", part ? part.color : "#080e1c");
  $("intro").hidden = n !== 1;
  $("outro").hidden = (b || a) !== LAST && a !== LAST;
  $("slider").value = n;
  $("slider").setAttribute("aria-valuetext", `Page ${n}: ${pages[n - 1].title}`);
  const range = a && b ? `${a}–${b}` : `${a || b}`;
  $("where").replaceChildren(`${range} of ${LAST} `, el("b", { textContent: pages[n - 1].title }));
  $("prev").disabled = (a || b) === 1;
  $("next").disabled = (b || a) === LAST;
  document.title = n === 1 ? "AI in One Page: From Agents to GPUs, by Ashish Patel" : `${pages[n - 1].title} | AI in One Page`;
  for (const [i, tab] of [...$("tabs").children].entries()) {
    tab.classList.toggle("passed", parts[i].page <= (a || 0));
    tab.toggleAttribute("aria-current", parts[i] === part);
  }
  const { text, title, line } = pages[n - 1];
  const rows = text ? ["Think of it", "Why it helps", "Watch out"].flatMap((k, i) => [el("dt", { textContent: k }), el("dd", { textContent: text[i] })]) : [];
  $("text").replaceChildren(...(text ? [el("h2", { textContent: title }), el("p", { textContent: line }), el("dl", {}, ...rows)] : []));
  const note = [a, b].map((p) => p && pages[p - 1].note).find(Boolean);
  if (note) $("text").append(el("p", { className: "fix", textContent: note }));
}

async function show(n, animate = true) {
  n = Math.min(LAST, Math.max(1, Math.round(n) || 1));
  const [a0, b0] = spread(current || n), [a, b] = spread(n);
  const forward = n > current;
  const first = !current;
  current = n;
  turning?.finish();
  if (location.hash !== "#" + n && !(first && n === 1)) history.replaceState(null, "", "#" + n);
  chrome(n);
  if (first || !animate || calm.matches || single.matches || (a === a0 && b === b0)) {
    fill(left, a);
    fill(right, b);
    if (single.matches && !first) scrollTo({ top: 0 });
  } else {
    // Wait briefly for the pictures so a page never turns to blank paper.
    await Promise.race([Promise.all([preload(a), preload(b)]), new Promise((r) => setTimeout(r, 700))]);
    if (current !== n) return;
    const front = el("div", { className: "face front" }), back = el("div", { className: "face back" });
    const leaf = el("div", { className: "leaf", ariaHidden: "true" }, front, back);
    fill(front, forward ? b0 : b);
    fill(back, forward ? a : a0);
    book.append(leaf);
    forward ? fill(right, b) : fill(left, a);
    const poses = ["rotateY(0deg)", "rotateY(-180deg)"];
    const turn = leaf.animate({ transform: forward ? poses : poses.reverse() }, { duration: 750, easing: "cubic-bezier(.45,.05,.25,1)", fill: "forwards" });
    turning = turn;
    turn.onfinish = () => {
      fill(left, a);
      fill(right, b);
      leaf.remove();
      if (turning === turn) turning = null;
    };
  }
  const step = single.matches ? 1 : 2;
  for (const p of [n + step, n + step + 1, n - step]) preload(p);
}

function go(direction) {
  const [a, b] = spread(current);
  const target = direction > 0 ? (b || a) + 1 : (a || b) - 1;
  if (target >= 1 && target <= LAST) show(target);
}

// Tabs and contents
parts.forEach((part, i) => {
  const tab = el("button", { type: "button", ariaLabel: `Part ${i + 1}: ${part.title}`, onclick: () => show(part.page) }, String(i + 1), el("span", { textContent: part.title }));
  tab.style.setProperty("--c", part.color);
  tab.style.setProperty("--i", i);
  $("tabs").append(tab);
});

function list(query = "") {
  const words = query.toLowerCase().split(/\s+/).filter(Boolean);
  const hit = (p) => words.every((w) => p.alt.toLowerCase().includes(w));
  const groups = [...parts.map((p, i) => ({ ...p, title: `Part ${i + 1}: ${p.title}` })), ...BOOK.extras].flatMap((group) => {
    const topics = pages.map((p, i) => ({ ...p, n: i + 1 })).filter((p) => p.n >= group.page && p.n <= group.end);
    const found = topics.filter((p) => (words.length ? hit(p) : p.text));
    if (words.length && !found.length) return [];
    const h = el("h3", {}, el("a", { href: "#" + group.page, textContent: group.title }));
    h.style.setProperty("--c", group.color);
    const name = (p) => (p.text || p.n === group.page ? p.title : `${p.title}, page ${p.n}`);
    return [h, el("ul", {}, ...found.map((p) => el("li", {}, el("a", { href: "#" + p.n }, name(p), el("span", { textContent: p.n })))))];
  });
  $("list").replaceChildren(...(groups.length ? groups : [el("p", { textContent: `No page mentions “${query}”. Try a shorter word.` })]));
}
$("open-contents").onclick = () => {
  $("find").value = "";
  list();
  $("contents").showModal();
};
$("close-contents").onclick = () => $("contents").close();
$("contents").onclick = (e) => (e.target === $("contents") || e.target.closest("a")) && $("contents").close();
$("find").oninput = (e) => list(e.target.value.trim());

// Turning pages
$("start").onclick = () => show(2);
$("prev").onclick = () => go(-1);
$("next").onclick = () => go(1);
left.onclick = (e) => e.target.closest("a") || go(-1);
right.onclick = (e) => e.target.closest("a") || go(1);
$("slider").oninput = (e) => ($("where").textContent = `${e.target.value} of ${LAST}`);
$("slider").onchange = (e) => show(+e.target.value);
addEventListener("keydown", (e) => {
  if ($("contents").open || e.target.matches("input") || e.ctrlKey || e.metaKey || e.altKey) return;
  const act = { ArrowRight: () => go(1), PageDown: () => go(1), ArrowLeft: () => go(-1), PageUp: () => go(-1), Home: () => show(1), End: () => show(LAST) }[e.key];
  if (act) {
    e.preventDefault();
    act();
  }
});
let touch = null;
book.addEventListener("touchstart", (e) => (touch = e.touches.length === 1 && (visualViewport?.scale ?? 1) < 1.05 ? e.touches[0] : null), { passive: true });
book.addEventListener("touchend", (e) => {
  if (!touch) return;
  const dx = e.changedTouches[0].clientX - touch.clientX, dy = e.changedTouches[0].clientY - touch.clientY;
  if (Math.abs(dx) > 45 && Math.abs(dx) > 1.5 * Math.abs(dy)) go(dx < 0 ? 1 : -1);
});
addEventListener("hashchange", () => show(+location.hash.slice(1)));
single.addEventListener("change", () => show(current, false));
show(+location.hash.slice(1) || 1, false);
