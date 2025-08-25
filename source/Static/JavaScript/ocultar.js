document.addEventListener("DOMContentLoaded", () => {
    const botnes = document.querySelectorAll(".btn-dia");
    const botnes2 = document.querySelectorAll(".btn-dia1");
    const contenedorDia = document.querySelectorAll(".Horas-dias-container");

    botnes.forEach(boton => {
        boton.addEventListener('click', () => {
            const esSeleccionado = boton.classList.contains('selected');

            if (esSeleccionado) {
                boton.classList.remove('selected');
                const input = boton.previousElementSibling;
                input.checked = false;

                contenedorDia.forEach(contenedor => {
                    contenedor.classList.add("Esconder");
                    contenedor.classList.remove("mostrar");
                });

                return;
            }

            botnes.forEach(b => b.classList.remove('selected'));
            boton.classList.add('selected');

            const input = boton.previousElementSibling;
            input.checked = true;

            contenedorDia.forEach(contenedor => {
                contenedor.classList.add("Esconder");
                contenedor.classList.remove("mostrar");
            });

            const MostrarContenedor = document.querySelector(`.Horas-dias${boton.dataset.dia}`);
            if (MostrarContenedor) {
                MostrarContenedor.classList.remove("Esconder");
                MostrarContenedor.classList.add("mostrar");
            }
        });
    });

    botnes2.forEach(boton => {
        boton.addEventListener('click', () => {
            const esSeleccionado = boton.classList.contains('selected2');

            if (esSeleccionado) {
                boton.classList.remove('selected2');
                const input2 = boton.previousElementSibling;
                input2.checked = false;
                return;
            }

            botnes2.forEach(b => b.classList.remove('selected2'));
            boton.classList.add('selected2');

            const input2 = boton.previousElementSibling;
            input2.checked = true;
        });
    });
});
