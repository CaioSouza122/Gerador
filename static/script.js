//animando a página
document.addEventListener("DOMContentLoaded", function() {
    const form = document.querySelector("form");
    form.style.opacity = 0;
    form.style.transition = "opacity 1s";
    setTimeout(() => {
        form.style.opacity = 1;
    }, 100);
});