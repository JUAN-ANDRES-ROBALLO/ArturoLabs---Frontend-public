export function updateMainMenu() {
  const mainMenuUl = document.getElementById('mainMenu').querySelector('ul');
  const selectedChildCI = localStorage.getItem('selectedChildCI');
  const selectedChildName = localStorage.getItem('selectedChildName');

  const childSpecificItems = mainMenuUl.querySelectorAll('.child-specific-menu-item');
  childSpecificItems.forEach(item => item.remove());

  let ninosACargoLink = mainMenuUl.querySelector('a[href="perfil_tutor.html"]');
  if (ninosACargoLink && ninosACargoLink.parentNode.tagName !== 'LI') {
      const li = document.createElement('li');
      ninosACargoLink.parentNode.insertBefore(li, ninosACargoLink);
      li.appendChild(ninosACargoLink);
  } else if (!ninosACargoLink) {
      const li = document.createElement('li');
      li.innerHTML = `<a href="perfil_tutor.html">Niños a Cargo</a>`;
      mainMenuUl.appendChild(li);
  }

  if (selectedChildCI) {
    const carnetLi = document.createElement('li');
    carnetLi.classList.add('child-specific-menu-item');
    carnetLi.innerHTML = `<a href="form_datos.html?ci=${selectedChildCI}">Carné (${selectedChildName || 'Niño'})</a>`;
    mainMenuUl.appendChild(carnetLi);

    const consultasVacunasLi = document.createElement('li');
    consultasVacunasLi.classList.add('child-specific-menu-item');
    consultasVacunasLi.innerHTML = `<a href="consultas_vacunas.html?ci=${selectedChildCI}">Consultas y Vacunas (${selectedChildName || 'Niño'})</a>`;
    mainMenuUl.appendChild(consultasVacunasLi);

    const datosNacimientoLi = document.createElement('li');
    datosNacimientoLi.classList.add('child-specific-menu-item');
    datosNacimientoLi.innerHTML = `<a href="form_madre.html?ci=${selectedChildCI}">Datos del nacimiento (${selectedChildName || 'Niño'})</a>`;
    mainMenuUl.appendChild(datosNacimientoLi);
  }
}

document.addEventListener("DOMContentLoaded", updateMainMenu);
