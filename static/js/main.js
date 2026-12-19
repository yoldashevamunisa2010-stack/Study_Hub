document.addEventListener("DOMContentLoaded", () => {
    const themeToggle = document.getElementById("themeToggle");
    if (themeToggle) {
        const savedTheme = localStorage.getItem("studyhub-theme");
        if (savedTheme === "dark") document.body.classList.add("dark-mode");
        const updateLabel = () => {
            const dark = document.body.classList.contains("dark-mode");
            themeToggle.innerHTML = `${dark ? "☀" : "◐"} <span>${dark ? "Yorug‘ rejim" : "Qorong‘i rejim"}</span>`;
        };
        updateLabel();
        themeToggle.addEventListener("click", () => {
            document.body.classList.toggle("dark-mode");
            localStorage.setItem("studyhub-theme", document.body.classList.contains("dark-mode") ? "dark" : "light");
            updateLabel();
        });
    }

    const resourceSearch = document.getElementById("resourceSearch");
    if (resourceSearch) {
        const cards = [...document.querySelectorAll("[data-resource-search]")];
        const emptyState = document.querySelector(".search-empty");
        resourceSearch.addEventListener("input", () => {
            const query = resourceSearch.value.trim().toLocaleLowerCase();
            let visible = 0;
            cards.forEach((card) => {
                const matches = card.dataset.resourceSearch.includes(query);
                card.hidden = !matches;
                if (matches) visible += 1;
            });
            if (emptyState) emptyState.hidden = visible !== 0;
        });
    }
});
