const container = document.querySelector(".container")
const btnRegistrar = document.getElementById("btn-Ingresar")
const btnIniciar = document.getElementById("btn-Registrar")

btnRegistrar.addEventListener("click",()=>{
    container.classList.remove("toggle");
});

btnIniciar.addEventListener("click",()=>{
    container.classList.add("toggle");
})