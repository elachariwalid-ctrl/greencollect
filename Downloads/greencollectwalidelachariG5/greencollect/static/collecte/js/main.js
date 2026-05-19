/* ============================================================
   GreenCollect — main.js
   Scripts principaux de l'application
   ============================================================ */

document.addEventListener('DOMContentLoaded', function () {

    /* ── Auto-dismiss des alertes Bootstrap après 4 s ────────── */
    const alerts = document.querySelectorAll('.alert.alert-dismissible');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 4000);
    });

    /* ── Confirmation avant suppression ─────────────────────── */
    const deleteForms = document.querySelectorAll('form[data-confirm]');
    deleteForms.forEach(function (form) {
        form.addEventListener('submit', function (e) {
            const msg = form.dataset.confirm || 'Confirmer la suppression ?';
            if (!window.confirm(msg)) {
                e.preventDefault();
            }
        });
    });

    /* ── Activer le lien sidebar courant ─────────────────────── */
    const currentPath = window.location.pathname;
    document.querySelectorAll('.sidebar .nav-link').forEach(function (link) {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    /* ── Tooltip Bootstrap (si utilisé) ─────────────────────── */
    const tooltipEls = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    tooltipEls.forEach(function (el) {
        new bootstrap.Tooltip(el);
    });

    /* ── Animation légère des stat-cards ─────────────────────── */
    const statCards = document.querySelectorAll('.stat-card');
    statCards.forEach(function (card, i) {
        card.style.opacity = '0';
        card.style.transform = 'translateY(16px)';
        card.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
        setTimeout(function () {
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, 100 + i * 80);
    });

});
