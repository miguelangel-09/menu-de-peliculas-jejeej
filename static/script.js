const menuButton = document.getElementById('menuButton');
const menuOptions = document.getElementById('menuOptions');
const peliculasContainer = document.getElementById('peliculas');

// Mostrar/ocultar menú
menuButton.addEventListener('click', () => {
  menuOptions.style.display = menuOptions.style.display === 'block' ? 'none' : 'block';
});

// Cuando se hace clic en una categoría
menuOptions.addEventListener('click', (e) => {
  if (e.target.classList.contains('option')) {
    const categoria = e.target.dataset.categoria;

    // Llamada al backend Flask
    fetch(`/peliculas/${categoria}`)
      .then(res => res.json())
      .then(data => mostrarPeliculas(data, categoria))
      .catch(err => console.error("Error al cargar películas:", err));

    // Ocultar el menú después de seleccionar
    menuOptions.style.display = "none";
  }
});

// Mostrar películas en la página
function mostrarPeliculas(peliculas, categoria) {
  peliculasContainer.innerHTML = `
    <h2>${categoria.toUpperCase()}</h2>
    ${peliculas.map(p => `
      <div class="pelicula">
        <h3>${p.titulo}</h3>
        <p>${p.desc}</p>
      </div>
    `).join('')}
  `;
}
