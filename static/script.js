document.addEventListener("DOMContentLoaded", function() {
    const toggle = document.getElementById("darkModeToggle");
    const body = document.body;
    const icon = toggle.nextElementSibling.querySelector("i");

    // Load saved mode
    if (localStorage.getItem("darkMode") === "true") {
        body.classList.add("dark-mode");
        toggle.checked = true;
        icon.classList.replace("fa-moon", "fa-sun");
    }

    toggle.addEventListener("change", function() {
        if (toggle.checked) {
            body.classList.add("dark-mode");
            localStorage.setItem("darkMode", "true");
            icon.classList.replace("fa-moon", "fa-sun");
        } else {
            body.classList.remove("dark-mode");
            localStorage.setItem("darkMode", "false");
            icon.classList.replace("fa-sun", "fa-moon");
        }
    });
});
