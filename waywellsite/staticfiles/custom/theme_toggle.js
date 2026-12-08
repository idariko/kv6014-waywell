const themeModal = document.getElementById('theme-modal');
const themeForm = document.getElementById('theme-form');
const themeInput = document.getElementById('theme-select');
const root = document.documentElement;

themeModal.addEventListener('shown.bs.modal', () => {
  themeForm.focus()
})

if (!localStorage.hasOwnProperty("ww-theme")) {
  localStorage["ww-theme"] = "light";
}

root.setAttribute("ww-theme", localStorage["ww-theme"]);
themeInput.value = localStorage["ww-theme"];

function switchTheme() {
  localStorage["ww-theme"] = themeInput.value;
  root.setAttribute("ww-theme", localStorage["ww-theme"]);
}





