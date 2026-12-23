try { const { look } = JSON.parse(localStorage.getItem("impossible-brand")); if (look === "light" || look === "dark") document.documentElement.dataset.look = look } catch {}
addEventListener("DOMContentLoaded", () => {
  const root = document.documentElement, button = document.querySelector("#look"), system = matchMedia("(prefers-color-scheme: dark)")
  const dark = () => root.dataset.look ? root.dataset.look === "dark" : system.matches
  const show = () => { button.setAttribute("aria-pressed", dark()); document.dispatchEvent(new CustomEvent("look", { detail: dark() ? "dark" : "light" })) }
  button.hidden = false
  button.addEventListener("click", () => {
    const wanted = dark() ? "light" : "dark"
    root.dataset.look = wanted === (system.matches ? "dark" : "light") ? "" : wanted  // back at the system, it follows the system again
    try { localStorage.setItem("impossible-brand", JSON.stringify({ ...JSON.parse(localStorage.getItem("impossible-brand")), look: root.dataset.look })) } catch {}
    show()
  })
  system.addEventListener("change", show)
  show()
})
