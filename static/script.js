function updateFormVisibility() {
    const inPunjab = document.getElementById("in_punjab").value;
    const personalUse = document.getElementById("personal_use").value;
    const detailsSection = document.getElementById("details_section");

    if (inPunjab === "no" || personalUse === "no") {
        detailsSection.classList.add("hidden");
    } else {
        detailsSection.classList.remove("hidden");
    }
}

window.onload = function () {
    const punjabSelect = document.getElementById("in_punjab");
    const personalSelect = document.getElementById("personal_use");

    if (punjabSelect && personalSelect) {
        punjabSelect.addEventListener("change", updateFormVisibility);
        personalSelect.addEventListener("change", updateFormVisibility);
        updateFormVisibility();
    }
};