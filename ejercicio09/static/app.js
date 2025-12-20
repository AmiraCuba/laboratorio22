fetch('/equipos')
    .then(response => response.json())
    .then(data => console.log("Equipos cargados desde la API:", data));