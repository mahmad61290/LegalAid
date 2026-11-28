function getSelectedRadio(name) {
    const selected = document.querySelector('input[name="' + name + '"]:checked');
    return selected ? selected.value : "yes";
}

function updateFormVisibility() {
    const detailsSection = document.getElementById("details_section");
    const eligibilityAlert = document.getElementById("eligibility_alert");

    if (!detailsSection) {
        return;
    }

    const inPunjab = getSelectedRadio("in_punjab");
    const personalUse = getSelectedRadio("personal_use");

    if (inPunjab === "no" || personalUse === "no") {
        detailsSection.classList.add("hidden");
        if (eligibilityAlert) {
            eligibilityAlert.classList.remove("hidden");
        }
    } else {
        detailsSection.classList.remove("hidden");
        if (eligibilityAlert) {
            eligibilityAlert.classList.add("hidden");
        }
    }
}

function filterReferenceCards() {
    const searchInput = document.getElementById("reference_search");
    if (!searchInput) {
        return;
    }

    const query = searchInput.value.toLowerCase();
    const cards = document.querySelectorAll(".ref-card");

    cards.forEach(function (card) {
        const text = card.textContent.toLowerCase();
        if (text.includes(query)) {
            card.classList.remove("hidden");
        } else {
            card.classList.add("hidden");
        }
    });
}

window.addEventListener("DOMContentLoaded", function () {
    const eligibilityRadios = document.querySelectorAll(
        'input[name="in_punjab"], input[name="personal_use"]'
    );

    eligibilityRadios.forEach(function (radio) {
        radio.addEventListener("change", updateFormVisibility);
    });

    updateFormVisibility();

    const searchInput = document.getElementById("reference_search");
    if (searchInput) {
        searchInput.addEventListener("input", filterReferenceCards);
    }
});