// Sum the engine's per-sheet counts. They already account for aliases,
// imported marks and review problems, and update after sync or a tab change.
document.addEventListener("DOMContentLoaded", () => {
    for (const part of document.querySelectorAll(".outline-2")) {
        const list = part.querySelector(".outline-text-2");
        if (!list?.querySelector("a[data-sheet-progress]")) continue;
        const count = document.createElement("span");
        count.className = "part-count";
        part.querySelector("h2").append(count);
        function update() {
            let done = 0, total = 0;
            for (const item of list.querySelectorAll(".progress-count")) {
                const [n, m] = item.textContent.split("/").map(Number);
                done += n;
                total += m;
            }
            count.hidden = !done;
            count.textContent = done + "/" + total;
            count.title = done + " of " + total + " problems done, excluding Looking back";
        }
        new MutationObserver(update).observe(list, {childList: true, subtree: true});
        update();
    }
});
