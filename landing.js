document.addEventListener("DOMContentLoaded", () => {
    const search = document.querySelector(".tex-site-search");
    if (search) document.getElementById("search").append(search);

    // The settings panel is inserted after the one-time progress import.
    function labelPanel() {
        const panel = document.querySelector(".progress-panel");
        if (!panel) return;
        const summary = panel.querySelector("summary");
        summary.title = summary.textContent;
        summary.setAttribute("aria-label", summary.textContent);
        panel.addEventListener("toggle", () => {
            if (panel.open) panel.scrollIntoView({block: "nearest"});
        });
        observer.disconnect();
    }
    const observer = new MutationObserver(labelPanel);
    observer.observe(document.body, {childList: true});
    labelPanel();

    function followAnchor() {
        if (location.hash === "#search") search?.querySelector("input").focus();
        // The sync panel's Privacy link and old bookmarks lead to the privacy page.
        if (/^#(?:outline-container-|text-)?privacy$/.test(location.hash)) {
            location.replace("privacy.html" + location.search);
            return;
        }
        // Keep bookmarks to the former GRH index, including Org's containers.
        if (/^#(?:outline-container-|text-)?(?:org[0-9a-f]{7}|sources)$/.test(location.hash)) {
            location.replace("grh.html" + location.search + location.hash);
        }
    }
    window.addEventListener("hashchange", followAnchor);
    followAnchor();
});
