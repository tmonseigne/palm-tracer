// Ajoute une glissière aux tableaux de deux figures légendées.
for (const table of document.querySelectorAll("table.image-comparison")) {
    const figures = [...table.querySelectorAll("figure")];
    if (figures.length !== 2) continue;

    const comparison = document.createElement("figure");
    comparison.className = "image-comparison-slider";
    // Sphinx transmet l’option :width: du tableau dans son style HTML.
    comparison.style.width = table.style.width;
    const viewport = document.createElement("div");
    viewport.className = "image-comparison-viewport";
    const caption = document.createElement("figcaption");
    const labels = figures.map((figure) => {
        const label = figure.querySelector("figcaption").cloneNode(true);
        // Sphinx ajoute un lien d’ancrage à la légende de chaque figure.
        label.querySelectorAll(".headerlink").forEach((link) => link.remove());
        return label.textContent.trim();
    });

    for (let index = 0; index < figures.length; index += 1) {
        const image = figures[index].querySelector("img").cloneNode();
        image.removeAttribute("style");
        viewport.append(image);
        const label = document.createElement("span");
        label.textContent = labels[index];
        caption.append(label);
    }

    const range = document.createElement("input");
    range.type = "range";
    range.value = "50";
    range.setAttribute("aria-label", `Comparer les images. À gauche, ${labels[0]}. À droite, ${labels[1]}.`);
    const update = () => {
        viewport.style.setProperty("--split", `${range.value}%`);
        range.setAttribute("aria-valuetext", `${range.value} % de l’image de gauche`);
    };
    range.addEventListener("input", update);
    update();
    viewport.append(range);
    comparison.append(viewport, caption);
    table.after(comparison);
    table.style.display = "none";
}
