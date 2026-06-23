// =========================
// E-Commerce Application
// script.js
// =========================

// Application Loaded
console.log("E-Commerce Application Loaded Successfully");

// =========================
// Delete Confirmation
// =========================

function confirmDelete() {

    return confirm(
        "Are you sure you want to delete this item?"
    );

}

// =========================
// Remove Cart Item
// =========================

function confirmRemove() {

    return confirm(
        "Remove this product from cart?"
    );

}

// =========================
// Auto Hide Error Messages
// =========================

setTimeout(() => {

    const errorBox =
        document.querySelector(
            ".error-message"
        );

    if (errorBox) {

        errorBox.style.display =
            "none";

    }

}, 3000);

// =========================
// Auto Hide Success Messages
// =========================

setTimeout(() => {

    const successBox =
        document.querySelector(
            ".success-message"
        );

    if (successBox) {

        successBox.style.display =
            "none";

    }

}, 3000);

// =========================
// Highlight Active Navbar
// =========================

document.addEventListener(
    "DOMContentLoaded",
    () => {

        const links =
            document.querySelectorAll(
                ".nav-links a"
            );

        links.forEach(link => {

            if (
                link.href ===
                window.location.href
            ) {

                link.style.background =
                    "#1e293b";

            }

        });

    }
);

// =========================
// Greeting Message
// =========================

document.addEventListener(
    "DOMContentLoaded",
    () => {

        const heading =
            document.querySelector(
                ".dashboard-header h1"
            );

        if (!heading) return;

        const hour =
            new Date().getHours();

        let greeting = "";

        if (hour < 12) {

            greeting =
                "Good Morning ☀️";

        }
        else if (hour < 18) {

            greeting =
                "Good Afternoon 🌤️";

        }
        else {

            greeting =
                "Good Evening 🌙";

        }

        heading.innerHTML =
            greeting +
            "<br>Admin Dashboard";

    }
);

// =========================
// Product Search
// =========================

document.addEventListener(
    "DOMContentLoaded",
    () => {

        const searchInput =
            document.getElementById(
                "searchProduct"
            );

        if (!searchInput) return;

        searchInput.addEventListener(
            "keyup",
            () => {

                let value =
                    searchInput.value
                    .toLowerCase();

                let cards =
                    document.querySelectorAll(
                        ".product-card"
                    );

                cards.forEach(card => {

                    let title =
                        card
                        .querySelector("h3")
                        .textContent
                        .toLowerCase();

                    if (
                        title.includes(value)
                    ) {

                        card.style.display =
                            "block";

                    }
                    else {

                        card.style.display =
                            "none";

                    }

                });

            }
        );

    }
);

// =========================
// Checkout Confirmation
// =========================

function placeOrder() {

    return confirm(
        "Confirm Order Placement?"
    );

}

// =========================
// Character Counter
// =========================

document.addEventListener(
    "DOMContentLoaded",
    () => {

        const textarea =
            document.querySelector(
                "textarea"
            );

        if (!textarea) return;

        const counter =
            document.createElement(
                "p"
            );

        counter.style.marginTop =
            "8px";

        textarea.parentNode
            .appendChild(counter);

        textarea.addEventListener(
            "input",
            () => {

                counter.innerText =
                    "Characters: " +
                    textarea.value.length;

            }
        );

    }
);