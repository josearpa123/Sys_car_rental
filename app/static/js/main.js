document.addEventListener('DOMContentLoaded', function () {

    // Sidebar toggle
    const toggleBtn = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar-wrapper');
    if (toggleBtn && sidebar) {
        toggleBtn.addEventListener('click', function () {
            sidebar.classList.toggle('collapsed');
        });
    }

    // Auto-dismiss alerts after 4 seconds
    document.querySelectorAll('.alert-dismissible').forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            bsAlert.close();
        }, 4000);
    });

    // Precio total automático en formulario de alquileres
    const fechaInicio = document.getElementById('fecha_inicio');
    const fechaFin = document.getElementById('fecha_fin');
    const precioDiaEl = document.getElementById('precio_dia_info');
    const precioTotalEl = document.getElementById('precio_total_preview');

    function calcularTotal() {
        if (!fechaInicio || !fechaFin || !precioDiaEl || !precioTotalEl) return;
        const inicio = new Date(fechaInicio.value);
        const fin = new Date(fechaFin.value);
        const precioDia = parseFloat(precioDiaEl.dataset.precio || 0);
        if (inicio && fin && fin > inicio && precioDia > 0) {
            const dias = Math.ceil((fin - inicio) / (1000 * 60 * 60 * 24));
            const total = dias * precioDia;
            precioTotalEl.textContent = `${dias} día(s) × $${precioDia.toFixed(2)} = $${total.toFixed(2)}`;
            precioTotalEl.parentElement.classList.remove('d-none');
        } else {
            precioTotalEl.parentElement.classList.add('d-none');
        }
    }

    if (fechaInicio) fechaInicio.addEventListener('change', calcularTotal);
    if (fechaFin) fechaFin.addEventListener('change', calcularTotal);

    const vehiculoSelect = document.getElementById('vehiculo_id');
    if (vehiculoSelect) {
        vehiculoSelect.addEventListener('change', function () {
            const selected = this.options[this.selectedIndex];
            if (precioDiaEl && selected.dataset.precio) {
                precioDiaEl.dataset.precio = selected.dataset.precio;
                precioDiaEl.textContent = `$${parseFloat(selected.dataset.precio).toFixed(2)}/día`;
                calcularTotal();
            }
        });
    }
});
