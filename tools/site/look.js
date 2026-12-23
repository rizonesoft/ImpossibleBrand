// What the visitor chose, for the desktop too. A saved text that is no choice counts as none, and the next choice replaces it.
function saved() {
  try { const all = JSON.parse(localStorage.getItem("impossible-brand")); return all && typeof all === "object" ? all : {} } catch { return {} }
}
function save(change) {
  try { localStorage.setItem("impossible-brand", JSON.stringify({ ...saved(), ...change })) } catch {}
}
if (["light", "dark"].includes(saved().look)) document.documentElement.dataset.look = saved().look
addEventListener("DOMContentLoaded", () => {
  const root = document.documentElement, button = document.querySelector("#look"), system = matchMedia("(prefers-color-scheme: dark)")
  const dark = () => root.dataset.look ? root.dataset.look === "dark" : system.matches
  const show = () => { button.setAttribute("aria-pressed", dark()); document.dispatchEvent(new CustomEvent("look", { detail: dark() ? "dark" : "light" })) }
  button.hidden = false
  button.addEventListener("click", () => {
    const wanted = dark() ? "light" : "dark"
    root.dataset.look = wanted === (system.matches ? "dark" : "light") ? "" : wanted  // back at the system, it follows the system again
    save({ look: root.dataset.look })
    show()
  })
  system.addEventListener("change", show)
  show()
})
