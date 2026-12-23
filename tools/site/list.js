const form = document.querySelector("form"), q = form.q, kind = form.kind, theme = form.theme
const cards = [...document.querySelectorAll("li[data-kind]")].map(el => ({ el, text: (el.querySelector("h3").textContent + " " + el.querySelector("code").textContent + " " + el.querySelector("code").textContent.replace(/[-_/.]/g, " ")).toLowerCase() }))
// Icons and cursors stand on a light and a dark ground, so that both can be judged.
for (const { el } of cards) if (el.dataset.kind === "icon" || el.dataset.kind === "cursor") el.querySelector(".art").append(el.querySelector("img").cloneNode())
function filter(save) {
  if (theme.value && kind.value !== "cursor") kind.value = "cursor"
  const wanted = q.value.toLowerCase().split(/\s+/).filter(Boolean)
  let total = 0
  for (const { el, text } of cards) {
    el.hidden = !!(kind.value && el.dataset.kind !== kind.value) || !!(theme.value && el.dataset.group !== theme.value) || !wanted.every(word => text.includes(word))
    if (!el.hidden) total++
  }
  for (const section of document.querySelectorAll("#list section")) {
    const shown = section.querySelectorAll("li[data-kind]:not([hidden])").length
    section.hidden = !shown
    section.querySelector("h2 span").textContent = shown
  }
  form.querySelector("output").textContent = total.toLocaleString("en") + (total === 1 ? " asset" : " assets")
  const empty = document.querySelector("#empty")
  empty.hidden = total > 0
  empty.querySelector("p").textContent = `"${q.value.trim()}" is not in ${kind.value ? (theme.value ? theme : kind).selectedOptions[0].text : "the list"}. Try a shorter word${kind.value ? ", or look in Everything" : ""}.`
  form.querySelector("[type=reset]").disabled = !q.value && !kind.value && !theme.value
  if (save) {
    const search = new URLSearchParams([...new FormData(form)].filter(([, value]) => value))
    // A card that this choice hides leaves the address, for a reload would clear the choice to show it.
    const hash = document.getElementById(location.hash.slice(1))?.hidden ? "" : location.hash
    history.replaceState(null, "", (search.size ? "?" + search : location.pathname) + hash)
  }
}
function open() {
  const card = document.getElementById(location.hash.slice(1))
  if (!card || !card.dataset.kind) return
  if (card.hidden) { q.value = kind.value = theme.value = ""; filter(true) }
  card.focus({ preventScroll: true })
  // The cards on the way get their real height only when they come near, and not every browser holds the place then.
  let turns = 30, last
  const heard = new AbortController()
  const settle = () => {
    if (!turns || location.hash.slice(1) !== card.id) return heard.abort()
    turns--
    if (card.getBoundingClientRect().top !== last) { card.scrollIntoView({ block: "center", behavior: "instant" }); last = card.getBoundingClientRect().top }
    requestAnimationFrame(settle)
  }
  for (const event of ["wheel", "touchstart", "keydown", "pointerdown"]) addEventListener(event, () => { turns = 0 }, { signal: heard.signal, passive: true })
  settle()
}
const asked = new URLSearchParams(location.search)
for (const field of [q, kind, theme]) field.value = asked.get(field.name) || ""
if (kind.selectedIndex < 0 || theme.selectedIndex < 0) q.value = kind.value = theme.value = ""  // a wrong value shows the whole list
kind.addEventListener("input", () => { if (kind.value !== "cursor") theme.value = "" })
form.addEventListener("input", () => filter(true))
form.addEventListener("reset", () => requestAnimationFrame(() => { filter(true); q.focus() }))
form.addEventListener("submit", event => event.preventDefault())
addEventListener("hashchange", open)
filter()
requestAnimationFrame(open)
