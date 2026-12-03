(function () {
  "use strict";

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // Año del footer
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Menú móvil
  var toggle = $(".nav-toggle");
  var nav = document.getElementById("nav");
  function setOpen(open) {
    nav.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () { setOpen(!nav.classList.contains("is-open")); });
    nav.addEventListener("click", function (ev) { if (ev.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") setOpen(false); });
  }

  // Scroll: progreso, header que se esconde, parallax (un solo rAF)
  var header = $(".site-header");
  var bar = $(".progress");
  var heroContent = $("[data-hero-content]");
  var pars = $$("[data-parallax]").map(function (el) {
    return { el: el, speed: parseFloat(el.dataset.parallax) || 0, box: el.parentElement };
  });
  var lastY = window.scrollY, ticking = false;

  function frame() {
    ticking = false;
    var y = window.scrollY, vh = window.innerHeight;
    var max = document.documentElement.scrollHeight - vh;
    if (bar) bar.style.setProperty("--p", max > 0 ? Math.min(1, y / max).toFixed(4) : 0);
    if (header) {
      header.classList.toggle("is-scrolled", y > 8);
      var menuOpen = nav && nav.classList.contains("is-open");
      header.classList.toggle("is-hidden", !menuOpen && y > 500 && y > lastY + 4);
      if (y < lastY - 4) header.classList.remove("is-hidden");
    }
    lastY = y;
    if (reduce) return;
    pars.forEach(function (p) {
      var r = p.box.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var off = (r.top + r.height / 2) - vh / 2;
      p.el.style.transform = "translate3d(0," + (-off * p.speed).toFixed(1) + "px,0)";
    });
    // El contenido del hero se desvanece suavemente al bajar
    if (heroContent && y < vh * 1.2) {
      heroContent.style.opacity = Math.max(0, 1 - y / (vh * 0.75)).toFixed(3);
      heroContent.style.transform = "translate3d(0," + (y * 0.12).toFixed(1) + "px,0)";
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  frame();

  // Revelados al entrar en pantalla
  var items = $$(".reveal, .reveal-img");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-in"); });
  }

  // Contadores animados
  function countUp(el) {
    var target = parseFloat(el.dataset.count), suffix = el.dataset.suffix || "";
    if (reduce || isNaN(target)) return;
    var t0 = null, dur = 1400;
    function step(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, (t - t0) / dur), eased = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(target * eased) + suffix;
      if (k < 1) requestAnimationFrame(step);
    }
    el.textContent = "0" + suffix;
    requestAnimationFrame(step);
  }
  var counters = $$("[data-count]");
  if ("IntersectionObserver" in window && counters.length) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { countUp(en.target); co.unobserve(en.target); }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  }

  // Tarjetas: inclinación 3D y luz que sigue al cursor (solo con mouse)
  if (!reduce && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    $$(".card").forEach(function (card) {
      card.addEventListener("pointermove", function (ev) {
        var r = card.getBoundingClientRect();
        var x = (ev.clientX - r.left) / r.width, y = (ev.clientY - r.top) / r.height;
        card.style.setProperty("--ry", ((x - 0.5) * 7).toFixed(2) + "deg");
        card.style.setProperty("--rx", ((0.5 - y) * 7).toFixed(2) + "deg");
        card.style.setProperty("--mx", (x * 100).toFixed(1) + "%");
        card.style.setProperty("--my", (y * 100).toFixed(1) + "%");
        card.classList.add("is-tilting");
      });
      card.addEventListener("pointerleave", function () {
        card.classList.remove("is-tilting");
        card.style.removeProperty("--rx");
        card.style.removeProperty("--ry");
      });
    });
  }

  // Galería de producto (con fundido)
  var main = document.getElementById("gallery-main");
  var thumbs = $$(".thumb");
  thumbs.forEach(function (t) {
    t.addEventListener("click", function () {
      thumbs.forEach(function (o) { o.removeAttribute("aria-current"); });
      t.setAttribute("aria-current", "true");
      main.classList.add("is-fading");
      var next = new Image();
      next.onload = next.onerror = function () {
        main.src = t.dataset.src;
        main.alt = t.dataset.alt;
        main.classList.remove("is-fading");
      };
      setTimeout(function () { next.src = t.dataset.src; }, reduce ? 0 : 180);
    });
  });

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
