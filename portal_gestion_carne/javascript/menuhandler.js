export function updateMainMenu() {
  const mainMenuUl = document.getElementById('mainMenu').querySelector('ul');
  const selectedChildCI = localStorage.getItem('selectedChildCI'); // Obtener la CI del niño seleccionado

  const childSpecificItems = mainMenuUl.querySelectorAll('.child-specific-menu-item');
  childSpecificItems.forEach(item => item.remove());

  if (selectedChildCI) {
    const carnetLi = document.createElement('li');
    carnetLi.classList.add('child-specific-menu-item');
    carnetLi.innerHTML = `<a href="form_datos.html?ci=${selectedChildCI}">Carné</a>`;
    mainMenuUl.appendChild(carnetLi);

    const consultasVacunasLi = document.createElement('li');
    consultasVacunasLi.classList.add('child-specific-menu-item');
    consultasVacunasLi.innerHTML = `<a href="consultas_vacunas.html?ci=${selectedChildCI}">Consultas y Vacunas</a>`;
    mainMenuUl.appendChild(consultasVacunasLi);

    const datosNacimientoLi = document.createElement('li');
    datosNacimientoLi.classList.add('child-specific-menu-item');
    datosNacimientoLi.innerHTML = `<a href="form_madre.html?ci=${selectedChildCI}">Datos del nacimiento</a>`;
    mainMenuUl.appendChild(datosNacimientoLi);
  }
}

document.addEventListener("DOMContentLoaded", updateMainMenu);
