function iniciarSesion() {

    const email    = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    if (email === "admin@nexus.com" && password === "1234") {
        window.location.href = "/dashboard";
    } else {
        alert("Correo o contraseña incorrectos");
    }

}
// ver contactos

function abrirModal(nombre, iniciales, telefono, correo, empresa, departamento) {

    const modal = document.getElementById("modalContacto");
    if (!modal) return;

    document.getElementById("modalNombre").textContent       = nombre;
    document.getElementById("modalAvatar").textContent       = iniciales;
    document.getElementById("modalTelefono").textContent     = telefono;
    document.getElementById("modalCorreo").textContent       = correo;
    document.getElementById("modalEmpresa").textContent      = empresa;
    document.getElementById("modalDepartamento").textContent = departamento;

    modal.classList.add("activo");

}

function cerrarModal() {

    const modal = document.getElementById("modalContacto");
    if (!modal) return;
    modal.classList.remove("activo");

}
// editar

function abrirModalEditar(id, nombre, telefono, correo, empresa, departamento, estado) {

    const modalEditar = document.getElementById("modalEditar");
    if (!modalEditar) return;
    const form = document.getElementById("formEditar");
    form.action = "/editar/" + id;

    document.getElementById("editarNombre").value       = nombre;
    document.getElementById("editarTelefono").value     = telefono;
    document.getElementById("editarCorreo").value       = correo;
    document.getElementById("editarEmpresa").value      = empresa;
    document.getElementById("editarDepartamento").value = departamento;
    document.getElementById("editarEstado").value       = estado;

    modalEditar.classList.add("activo");

}

function cerrarModalEditar() {

    const modalEditar = document.getElementById("modalEditar");
    if (!modalEditar) return;
    modalEditar.classList.remove("activo");

}
// MODAL AGREGAR CONTACTO

function abrirAgregar() {

    const modalAgregar = document.getElementById("modalAgregar");
    if (!modalAgregar) return;
    modalAgregar.classList.add("activo");

}

function cerrarAgregar() {

    const modalAgregar = document.getElementById("modalAgregar");
    if (!modalAgregar) return;
    modalAgregar.classList.remove("activo");

}

// Cerrar las modals

window.onclick = function(e) {

    const modal        = document.getElementById("modalContacto");
    const modalEditar  = document.getElementById("modalEditar");
    const modalAgregar = document.getElementById("modalAgregar");

    if (modal && e.target === modal)               cerrarModal();
    if (modalEditar && e.target === modalEditar)   cerrarModalEditar();
    if (modalAgregar && e.target === modalAgregar) cerrarAgregar();

};

// Filtral
function filtrarTabla() {

    const buscar      = (document.getElementById("buscarTabla")?.value || "").toLowerCase();
    const estado      = document.getElementById("filtroEstado")?.value || "";
    const departamento = document.getElementById("filtroDepartamento")?.value || "";

    const filas = document.querySelectorAll("#tablaBody tr");

    filas.forEach(function(fila) {

        const texto      = fila.textContent.toLowerCase();
        const estadoFila = fila.querySelector(".estado")?.textContent.trim() || "";
        const deptoFila  = fila.querySelectorAll("td")[2]?.textContent.trim() || "";

        const coincideBuscar = texto.includes(buscar);
        const coincideEstado = estado === "" || estadoFila === estado;
        const coincideDepto  = departamento === "" || deptoFila === departamento;

        fila.style.display = (coincideBuscar && coincideEstado && coincideDepto) ? "" : "none";

    });

}