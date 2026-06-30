// Optional JS to make alerts disappear after 4 seconds
document.addEventListener('DOMContentLoaded', function() {
    setTimeout(function() {
        let alerts = document.querySelectorAll('.alert:not(.alert-info)'); // exclude the blue info box
        alerts.forEach(function(alert) {
            // Fade out effect
            alert.style.transition = "opacity 0.5s ease";
            alert.style.opacity = 0;
            setTimeout(() => alert.remove(), 500);
        });
    }, 4000);
});