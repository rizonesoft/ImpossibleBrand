// The same committed pixels on both grounds make small differences visible.
for (const pair of document.querySelectorAll(".pair")) {
    pair.querySelector(".dark").append(pair.querySelector(".light div").cloneNode(true));
}
const form = document.querySelector("form");
function filter() {
    const state = form.querySelector("#state").value;
    const category = form.querySelector("#category").value;
    const query = form.querySelector("#search").value.trim().toLowerCase();
    let total = 0;
    for (const section of document.querySelectorAll("section")) {
        let count = 0;
        for (const card of section.querySelectorAll("article")) {
            const data = card.dataset;
            const label = data.key + " " + card.querySelector("h3").textContent.toLowerCase();
            card.hidden = !!((state && state !== data.state && state !== card.querySelector(".verdict")?.dataset.verdict) || (category && category !== data.category) || !label.includes(query));
            if (!card.hidden) count++;
        }
        section.hidden = count === 0;
        section.querySelector("h2 span").textContent = count;
        total += count;
    }
    form.querySelector("output").textContent = total + (total === 1 ? " icon" : " icons");
    const empty = document.querySelector("#empty");
    empty.hidden = total !== 0;
    const labels = Array.from(form.querySelectorAll("option:checked"), option => option.textContent);
    empty.querySelector("p").textContent = [...labels, query].filter(Boolean).join(" · ");
}
form.addEventListener("input", filter);
form.addEventListener("reset", () => requestAnimationFrame(filter));
form.addEventListener("submit", event => event.preventDefault());
window.addEventListener("pageshow", filter);
