const opcion = document.getElementById('User');
const menu = document.querySelector('.Menu');

opcion.addEventListener("click", function(event) {
    event.stopPropagation(); 
    menu.classList.toggle("Mostrar");
});

document.addEventListener("click", function(event) {
    if (!menu.contains(event.target) && !opcion.contains(event.target)) {
        menu.classList.remove("Mostrar");
    }
});

menu.addEventListener('click', function(event) {
    if (event.target.tagName !== 'A') {
        event.stopPropagation();
    }
});