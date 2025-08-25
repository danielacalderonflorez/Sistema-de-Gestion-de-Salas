function Mostrar_Contraseña() {
    var PasswordInput = document.getElementById("Mostrar");
    var Icono = document.getElementById("Icon");

    if (PasswordInput.type === "password") {
        PasswordInput.type = "text";
        Icono.classList.remove("fa-lock");
        Icono.classList.add("fa-lock-open");
    } else{
        PasswordInput.type = "password";
        Icono.classList.remove("fa-lock-open");
        Icono.classList.add("fa-lock");
    }
}

function Mostrar_Contraseña2() {
    var PasswordInput = document.getElementById("Mostrar2");
    var Icono = document.getElementById("Icon2");

    if (PasswordInput.type === "password") {
        PasswordInput.type = "text";
        Icono.classList.remove("fa-lock");
        Icono.classList.add("fa-lock-open");
    } else{
        PasswordInput.type = "password";
        Icono.classList.remove("fa-lock-open");
        Icono.classList.add("fa-lock");
    }
}