// Main Interactivity for ProManage

document.addEventListener('DOMContentLoaded', () => {
    // Auto-dismiss alerts
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-20px)';
            setTimeout(() => alert.remove(), 600);
        }, 4000);
    });

    // Add focusing effect to form inputs
    const inputs = document.querySelectorAll('input, textarea, select');
    inputs.forEach(input => {
        input.addEventListener('focus', () => {
            input.parentElement.classList.add('is-focused');
        });
        input.addEventListener('blur', () => {
            input.parentElement.classList.remove('is-focused');
        });
    });

    // Product gallery interactions
    const galleryThumbs = document.querySelectorAll('.gallery-thumb');
    const resetActiveStates = () => galleryThumbs.forEach(btn => btn.classList.remove('is-active'));

    galleryThumbs.forEach(button => {
        button.addEventListener('click', () => {
            const targetSelector = button.dataset.target;
            const targetImage = document.querySelector(targetSelector);
            if (!targetImage) {
                return;
            }

            const newSrc = button.dataset.src;
            if (newSrc) {
                targetImage.src = newSrc;
            }

            resetActiveStates();
            button.classList.add('is-active');
        });
    });
});
