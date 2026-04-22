// Main JavaScript for Hasaki clone
document.addEventListener('DOMContentLoaded', function () {
    console.log('DOM Fully Loaded and Parsed');
    // Initialization code for sliders, tabs could be added here

    // Initialize Hero Swiper
    var heroSwiper = new Swiper(".heroSwiper", {
        loop: true,
        autoplay: {
            delay: 3000,
            disableOnInteraction: false,
        },
        effect: "fade",
        fadeEffect: {
            crossFade: true
        },
        navigation: {
            nextEl: ".swiper-button-next",
            prevEl: ".swiper-button-prev",
        }
    });
});
