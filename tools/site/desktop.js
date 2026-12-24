const data = JSON.parse(document.querySelector("#data").textContent), desk = document.querySelector("#desk")
const calm = matchMedia("(prefers-reduced-motion: reduce)"), phone = matchMedia("(max-width: 760px)")
let look = "light", ground = "", state = saved(), folder = "folder", icon = data.icons.folder.find(i => i[0] === "folder_closed") || data.icons.folder[0]
if (!data.wallpapers.includes(state.wallpaper)) state.wallpaper = data.wallpapers[0]
if (!Object.keys(data.themes).includes(state.cursors)) state.cursors = Object.keys(data.themes)[0]
function keep(change) {
  Object.assign(state, change)
  save(change)
}
function el(tag, attributes, ...children) {
  const made = document.createElement(tag)
  for (const [name, value] of Object.entries(attributes || {})) {
    if (typeof value === "function") made.addEventListener(name, value)
    else if (value !== false && value != null) made.setAttribute(name, value === true ? "" : value)
  }
  made.append(...children.filter(child => child != null))
  return made
}
const file = (name, size) => `pack/icons/color/${size}/${name}.png`
// A picture for each screen scale, so that one picture pixel stays one screen pixel.
const picture = (name, size) => {
  const near = scale => data.sizes.find(n => n >= size * scale)
  return el("img", { loading: "lazy", src: file(name, size), srcset: [1, 1.5, 2].map(s => `${file(name, near(s))} ${s}x`).join(", "), width: size, height: size, alt: "", draggable: "false" })
}
const glyph = path => { const box = el("span", { "aria-hidden": "true" }); box.innerHTML = `<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor"><path d="${path}"/></svg>`; return box }

// The ground
const wall = el("img", { class: "wall", alt: "", sizes: "max(100vw, calc(178svh - 108px))", draggable: "false" })
function paint() {
  const name = `${state.wallpaper}-${look}`, small = `pack/previews/wallpapers/${name}`
  if (wall.dataset.name === name) return
  wall.dataset.name = name
  wall.srcset = `${small}.webp 640w, ${small}-1600.webp 1600w, ${small}-2560.webp 2560w`
  wall.src = `${small}-1600.webp`
}

// The cursors: every role of the chosen theme with its own click point
const rules = document.head.appendChild(el("style"))
function cursors() {
  const roles = data.cursors[state.cursors], rule = (selector, role, rest) => {
    const [x, y] = roles[role], path = `pack/previews/${state.cursors}/${role}`
    return `${selector} { cursor: url("${path}.png") ${x} ${y}, ${rest}; cursor: image-set(url("${path}.png") 1x, url("${path}-64.png") 2x) ${x} ${y}, ${rest} }`
  }
  rules.textContent = [rule("#desk", "default", "default"), rule("#desk :is(button, a, select, label)", "pointer", "pointer"), rule("#desk input[type=search]", "text", "text"),
    rule("#desk .window:not(.full) .title", "move", "move"), rule("#desk .window:not(.full) .title:active", "grabbing", "grabbing"), rule("#desk .window .title button", "pointer", "pointer"), rule("#desk .corner", "se-resize", "se-resize"),
    ...Object.keys(roles).map(role => rule(`#desk [data-role="${role}"]`, role, "default"))].join("\n")
}
// A browser shows only the first picture of a moving cursor. Its pad carries the moving one instead.
const moving = el("img", { id: "moving", alt: "", hidden: true })
let mouse = null, next = 0
// While it shows, each frame looks at what is under the mouse, for a window can close, scroll or be covered while the mouse stands still.
function follow() {
  cancelAnimationFrame(next)
  const role = mouse && !calm.matches && document.elementFromPoint(mouse.x, mouse.y)?.closest("#desk [data-moves]")?.dataset.role
  moving.hidden = !role
  if (!role) return
  const [x, y] = data.cursors[state.cursors][role], box = desk.getBoundingClientRect(), src = `pack/previews/${state.cursors}/${role}.webp`
  if (!moving.src.endsWith(src)) moving.src = src
  moving.style.transform = `translate(${mouse.x - box.left - x}px, ${mouse.y - box.top - y}px)`
  next = requestAnimationFrame(follow)
}
desk.addEventListener("pointermove", event => { mouse = event.pointerType === "mouse" ? { x: event.clientX, y: event.clientY } : null; follow() })
desk.addEventListener("pointerleave", () => { mouse = null; follow() })

// The windows
const views = {
  explorer: { title: "File Explorer", icon: "file_explorer", fill: explorer },
  sizes: { title: "Icon sizes", icon: "magnifier", fill: sizes, wide: true },
  cursors: { title: "Cursors", icon: "device_mouse", fill: pads },
  look: { title: "Personalise", icon: "settings_personalization", fill: personalise },
}
const open = {}
function raise(win) {
  // Counted afresh each time, so that no number ever reaches that of the start menu and the taskbar.
  const others = [...desk.querySelectorAll(".window")].filter(each => each !== win).sort((a, b) => a.style.zIndex - b.style.zIndex)
  ;[...others, win].forEach((each, i) => { each.style.zIndex = 10 + i; each.classList.toggle("active", each === win) })
}
function marks() { for (const button of desk.querySelectorAll(".taskbar [data-view]")) button.setAttribute("aria-expanded", !!open[button.dataset.view]) }
function close(name) {
  const { win, from } = open[name]
  delete open[name]
  win.remove(); marks()
  const next = Object.values(open).map(each => each.win).sort((a, b) => b.style.zIndex - a.style.zIndex)[0]
  if (next) raise(next)
  ;(from?.isConnected ? from : desk.querySelector(`.taskbar [data-view="${name}"]`)).focus({ preventScroll: true })
}
// What was pressed, for Safari gives a pressed button no focus.
let pressed = null
desk.addEventListener("click", event => { pressed = event.target.closest("button") }, true)
function show(name, focus = true) {
  const view = views[name], held = pressed
  // What the start menu opens goes back to its button, for the menu itself is gone by then.
  const from = start?.contains(held) ? desk.querySelector("[data-start]") : held
  menu(false)
  if (!open[name]) {
    const count = Object.keys(open).length
    const win = el("section", { class: view.wide ? "window wide" : "window", role: "dialog", "aria-label": view.title, tabindex: "-1", pointerdown: () => raise(win), focusin: () => raise(win) })
    const boxed = () => ({ left: win.offsetLeft, top: win.offsetTop, width: win.offsetWidth, height: win.offsetHeight })
    const place = (box, x, y) => {
      win.style.left = Math.min(desk.clientWidth - 90, Math.max(90 - box.width, box.left + x)) + "px"
      win.style.top = Math.min(desk.clientHeight - 94, Math.max(0, box.top + y)) + "px"
    }
    const grow = (box, x, y) => {
      win.style.width = Math.max(320, Math.min(desk.clientWidth - box.left, box.width + x)) + "px"
      win.style.height = Math.max(260, Math.min(desk.clientHeight - 50 - box.top, box.height + y)) + "px"
    }
    win.addEventListener("keydown", event => {
      if (event.key === "Escape") { event.stopPropagation(); return close(name) }
      const way = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[event.key]
      if (!way || event.ctrlKey || event.altKey || event.metaKey || fixed(win) || !(event.target === win || event.target.closest(".title"))) return
      event.preventDefault()
      ;(event.shiftKey ? grow : place)(boxed(), way[0] * 24, way[1] * 24)
    })
    const full = () => { win.classList.toggle("full"); tell(win); if (!fixed(win)) place(boxed(), 0, 0) }
    const title = el("div", { class: "title", dblclick: event => { if (!event.target.closest("button")) full() } }, picture(view.icon, 16), el("h2", null, view.title),
      el("button", { type: "button", "data-act": "full", "aria-label": "Fill the desktop", click: full }),
      el("button", { type: "button", "aria-label": `Close ${view.title}`, click: () => close(name) }, glyph("M1.5 1.5l9 9M10.5 1.5l-9 9")))
    win.append(title)
    win.append(view.fill(win), el("div", { class: "corner", "aria-hidden": "true" }))
    drag(win, title, boxed, place)
    drag(win, win.lastChild, boxed, grow)
    desk.append(win)
    win.style.left = Math.max(12, Math.min(desk.clientWidth - win.offsetWidth - 12, (desk.clientWidth - win.offsetWidth) / 2 + count * 34)) + "px"
    win.style.top = Math.max(6, Math.min(desk.clientHeight - win.offsetHeight - 56, (desk.clientHeight - win.offsetHeight) / 2 - 24 + count * 30)) + "px"
    open[name] = { win, from }
    tell(win)
  } else {
    if (from && !open[name].win.contains(from)) open[name].from = from  // it goes back to what asked for it last
    refill(name)
  }
  raise(open[name].win); marks(); reveal(open[name].win)
  if (focus) open[name].win.focus({ preventScroll: true })
}
// On a phone the folders stand in one row, and the chosen one may be out of it.
function reveal(win) {
  const chosen = win.querySelector(".split nav [aria-current]")
  if (chosen) chosen.parentNode.scrollLeft = chosen.offsetLeft - 40
}
function refill(name) {
  if (!open[name]) return
  const { win } = open[name], held = win.contains(document.activeElement) && document.activeElement.dataset.key
  win.children[1].replaceWith(views[name].fill(win))
  if (held) win.querySelector(`[data-key="${held}"]`)?.focus({ preventScroll: true })
  reveal(win)
}
const fixed = win => phone.matches || win.classList.contains("full")
// What a screen reader hears of a window: its button by what it does next, and the keys only while they move it.
function tell(win) {
  const button = win.querySelector("[data-act=full]"), full = win.classList.contains("full")
  button.setAttribute("aria-label", full ? "Restore the window" : "Fill the desktop")
  button.replaceChildren(glyph(full ? "M3.5 3.5v-2h7v7h-2M1.5 3.5h7v7h-7z" : "M1.5 1.5h9v9h-9z"))
  if (fixed(win)) win.removeAttribute("aria-description")
  else win.setAttribute("aria-description", "The arrow keys move the window, and with Shift they size it.")
}
// A window that can move stays in reach. One that fills the desktop keeps the place that it goes back to.
function inside(win) {
  if (fixed(win)) return
  win.style.left = Math.max(0, Math.min(desk.clientWidth - win.offsetWidth, win.offsetLeft)) + "px"
  win.style.top = Math.max(0, Math.min(desk.clientHeight - 94, win.offsetTop)) + "px"
}
phone.addEventListener("change", () => { for (const { win } of Object.values(open)) { tell(win); inside(win) } })
function drag(win, handle, boxed, move) {
  handle.addEventListener("pointerdown", event => {
    if (event.target.closest("button") || event.button || fixed(win)) return
    const box = boxed(), x = event.clientX, y = event.clientY
    // Firefox does not tell of a button that goes up outside the page, so the next move without a button ends it.
    const step = e => e.buttons ? move(box, e.clientX - x, e.clientY - y) : handle.releasePointerCapture(event.pointerId)
    handle.setPointerCapture(event.pointerId)
    handle.addEventListener("pointermove", step)
    handle.addEventListener("lostpointercapture", () => handle.removeEventListener("pointermove", step), { once: true })
  })
}
// The desktop and the side of the explorer show a folder with one picture.
const faces = { folder: "folder_closed", drive: "computer", file: "folder_documents", system: "control_panel", app: "folder_libraries", identity: "file_image" }
const pick = found => el("button", { type: "button", "data-icon": found[0], click: () => { icon = found; show("sizes") } }, picture(found[0], 48), found[1])
const mark = ([name, address, path]) => el("a", { href: `#${address}`, class: "mark" }, el("img", { loading: "lazy", src: `pack/${path}`, alt: "", draggable: "false" }), name)
function explorer(win) {
  const names = { ...data.folders, identity: "Identity" }, holds = key => key === "identity" ? data.identity : data.icons[key]
  win.querySelector("h2").textContent = `${names[folder]} - File Explorer`
  return el("div", { class: "body split" },
    el("nav", { "aria-label": "Folders" }, ...Object.entries(names).map(([key, name]) => el("button", { type: "button", "data-key": key, "aria-current": key === folder && "true", click: () => { folder = key; refill("explorer") } }, picture(faces[key], 16), `${name} (${holds(key).length})`))),
    el("div", { class: "files", role: "group", "aria-label": names[folder] }, ...holds(folder).map(folder === "identity" ? mark : pick)),
    el("p", { class: "status" }, `${holds(folder).length} items`))
}
function sizes() {
  const scale = devicePixelRatio || 1, on = ground || look
  return el("div", { class: "body" },
    el("div", { class: "choose" }, el("label", { style: "display: grid; gap: 6px" }, "Icon", el("select", { id: "which", "data-key": "which", change: event => { icon = Object.values(data.icons).flat().find(i => i[0] === event.target.value); refill("sizes") } },
      ...Object.entries(data.icons).map(([key, group]) => el("optgroup", { label: data.folders[key] }, ...group.map(i => el("option", { value: i[0], selected: i[0] === icon[0] }, i[1])))))),
      el("a", { href: `#${icon[2]}`, style: "min-height: 40px; display: inline-flex; align-items: center" }, "Show it in the list"),
      radios("ground", "", [["light", "On light"], ["dark", "On dark"]], on, value => { ground = value; refill("sizes") })),
    el("div", { class: on === "dark" ? "sizes-row night" : "sizes-row", role: "group", "aria-label": `${icon[1]} at every size` }, ...data.sizes.map(n => el("figure", null,
      el("img", { src: file(icon[0], n), alt: `${icon[1]} at ${n} pixels`, style: `width: ${n / scale}px; height: ${n / scale}px` }), el("a", { href: file(icon[0], n), download: true, "aria-label": `PNG of ${n} pixels` }, String(n))))),
    el("p", null, "Each size is its own picture, and one picture pixel is one pixel of your screen."))
}
const radios = (name, legend, options, chosen, change, extra) => el("fieldset", { class: extra }, el("legend", { class: legend ? null : "hush" }, legend || "Ground"), ...options.map(([value, label, image]) =>
  el("label", null, image, el("input", { type: "radio", name, value, "data-key": name + value, checked: value === chosen, change: () => change(value) }), label)))
// Radio buttons of one name are one group in the whole page, so each window has a name of its own.
const themes = place => radios(`cursors-${place}`, "Cursor theme", Object.entries(data.themes), state.cursors, value => { keep({ cursors: value }); cursors(); refill("cursors"); refill("look") })
function pads() {
  return el("div", { class: "body" }, themes("pads"), el("div", { class: "pads" }, ...Object.entries(data.cursors[state.cursors]).map(([role, [, , moves]]) =>
    el("div", { "data-role": role, "data-moves": moves || false }, el("img", { loading: "lazy", src: `pack/previews/${state.cursors}/${role}.${moves && !calm.matches ? "webp" : "png"}`, width: 32, height: 32, alt: "", draggable: "false" }), role))))
}
function personalise() {
  const papers = data.wallpapers.map(name => [name, name[0].toUpperCase() + name.slice(1), el("img", { src: `pack/previews/wallpapers/${name}-${look}.webp`, alt: "" })])
  return el("div", { class: "body" }, radios("wallpaper", "Wallpaper", papers, state.wallpaper, value => { keep({ wallpaper: value }); paint() }, "papers"),
    radios("look", "Look", [["light", "Light"], ["dark", "Dark"]], look, value => { if (value !== look) document.querySelector("#look").click() }), themes("look"))
}

// The start menu and its search
let start = null
function menu(on) {
  const button = desk.querySelector("[data-start]")
  if (!on) { start?.remove(); start = null; button?.setAttribute("aria-expanded", "false"); return }
  const all = Object.values(data.icons).flat(), files = el("div", { class: "files", role: "group", "aria-label": "Icons" }), heading = el("h2", null, "Programs")
  const fill = query => {
    const found = query ? all.filter(i => (i[0].replaceAll("_", " ") + " " + i[1]).toLowerCase().includes(query)) : data.icons.app
    heading.textContent = query ? (found.length ? `Found ${found.length}` : "Nothing has that name") : "Programs"
    files.replaceChildren(...found.map(pick))
  }
  start = el("section", { class: "start", role: "dialog", "aria-label": "Start", keydown: event => { if (event.key === "Escape") { menu(false); button.focus() } } },
    el("input", { type: "search", "aria-label": "Search the icons", placeholder: "Search the icons", autocomplete: "off", input: event => fill(event.target.value.trim().toLowerCase()) }), heading, files)
  heading.setAttribute("aria-live", "polite")
  fill("")
  desk.append(start)
  button.setAttribute("aria-expanded", "true")
  start.querySelector("input").focus({ preventScroll: true })
}
desk.addEventListener("pointerdown", event => { if (start && !event.target.closest(".start, [data-start]")) menu(false) })

const shortcut = (name, label, act) => el("button", { type: "button", "data-shortcut": label, click: act }, picture(name, 48), label)
const task = (view, name) => el("button", { type: "button", "data-view": view, "aria-expanded": "false", "aria-label": views[view].title, click: () => open[view]?.win.classList.contains("active") ? close(view) : show(view) }, picture(name, 24))
const clock = el("time")
const tick = () => { const now = new Date(); clock.replaceChildren(now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }), el("br"), now.toLocaleDateString()) }
desk.replaceChildren(wall,
  el("div", { class: "shortcuts" }, ...Object.entries(faces).map(([key, name]) => shortcut(name, data.folders[key] || "Identity", () => { folder = key; show("explorer") })),
    shortcut("device_mouse", "Cursors", () => show("cursors")), shortcut("settings_personalization", "Personalise", () => show("look"))),
  el("div", { class: "taskbar" }, el("div", null, el("button", { type: "button", "data-start": true, "aria-expanded": "false", "aria-label": "Start", click: () => menu(!start) }, el("img", { src: "pack/identity/png/os_logo_24.png", srcset: "pack/identity/png/os_logo_48.png 2x", width: 24, height: 24, alt: "" })),
    ...Object.entries(views).map(([key, view]) => task(key, view.icon))), clock), moving)
calm.addEventListener("change", () => { moving.hidden = true; refill("cursors") })
document.addEventListener("look", event => { look = event.detail; paint(); refill("look"); refill("sizes") })
let scale = devicePixelRatio
addEventListener("resize", () => {
  for (const { win } of Object.values(open)) inside(win)
  if (scale !== devicePixelRatio) { scale = devicePixelRatio; refill("sizes") }
})
cursors(); tick(); setInterval(tick, 10000)
const wanted = Object.values(data.icons).flat().find(i => i[0] === new URLSearchParams(location.search).get("icon"))
if (wanted) { icon = wanted; show("sizes") }
else if (!phone.matches) show("explorer", false)
