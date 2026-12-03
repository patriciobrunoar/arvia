(function () {
  "use strict";

  // Año del footer
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Header: borde al scrollear
  var header = document.querySelector(".site-header");
  function onScroll() { header && header.classList.toggle("is-scrolled", window.scrollY > 8); }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Menú móvil
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("nav");
  if (toggle && nav) {
    function setOpen(open) {
      nav.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
    }
    toggle.addEventListener("click", function () { setOpen(!nav.classList.contains("is-open")); });
    nav.addEventListener("click", function (ev) { if (ev.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") setOpen(false); });
  }

  // Galería de producto
  var main = document.getElementById("gallery-main");
  var thumbs = document.querySelectorAll(".thumb");
  thumbs.forEach(function (t) {
    t.addEventListener("click", function () {
      main.src = t.dataset.src;
      main.alt = t.dataset.alt;
      thumbs.forEach(function (o) { o.removeAttribute("aria-current"); });
      t.setAttribute("aria-current", "true");
    });
  });

  // Aparición suave al scrollear
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-in"); });
  }

  // Formulario → WhatsApp
  var form = document.getElementById("consulta");
  if (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = new FormData(form);
      var v = function (k) { return (d.get(k) || "").toString().trim(); };
      var lines = ["Hola! Quiero hacer una consulta a Arvia."];
      if (v("producto")) lines.push("Producto: " + v("producto"));
      if (v("modelo")) lines.push("Pick-up: " + v("modelo") + (v("anio") ? " (" + v("anio") + ")" : ""));
      else if (v("anio")) lines.push("Año / versión: " + v("anio"));
      if (v("mensaje")) lines.push("Mensaje: " + v("mensaje"));
      if (v("nombre")) lines.push("Nombre: " + v("nombre"));
      var url = "https://wa.me/" + (window.ARVIA_WA || "") + "?text=" + encodeURIComponent(lines.join("\n"));
      window.open(url, "_blank", "noopener");
    });
  }
})();
