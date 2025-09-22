function mostrarImagen() {
    const nombre = document.getElementById('nombre').value.trim().toLowerCase();
    if(nombre === "") {
        alert("Por favor escribe tu nombre");
        return;
    }

    const ultimaLetra = nombre.charAt(nombre.length - 1);
    const letras = "abcdefghijklmnopqrstuvwxyzñ";
    const index = letras.indexOf(ultimaLetra);

    if(index === -1) {
        alert("La última letra de tu nombre no corresponde a ninguna imagen");
        return;
    }

    const rutaImagen = `flores/${index + 1}_flor.jpeg`;

    document.getElementById('mensaje').innerText = `Tu última letra es '${ultimaLetra.toUpperCase()}'`;
    document.getElementById('resultado').innerHTML = `<img src="${rutaImagen}" alt="Imagen de la letra ${ultimaLetra}">`;
}
