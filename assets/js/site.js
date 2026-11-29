/* Keramika Alea — delovanje strani */
(function () {
  "use strict";

  document.documentElement.classList.add("js");
  var doc = document;
  var header = doc.getElementById("siteHeader");
  var nav = doc.getElementById("primaryNav");
  var navToggle = doc.querySelector(".nav-toggle");

  /* ---------- Glava: senca ob drsenju ---------- */
  if (header) {
    var ticking = false;
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        header.classList.toggle("is-scrolled", window.scrollY > 8);
        ticking = false;
      });
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Mobilna navigacija ---------- */
  if (nav && navToggle) {
    var setNav = function (open) {
      nav.classList.toggle("is-open", open);
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      doc.body.classList.toggle("nav-open", open);
    };
    navToggle.addEventListener("click", function () {
      setNav(!nav.classList.contains("is-open"));
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setNav(false);
    });
    doc.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        setNav(false);
        navToggle.focus();
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth > 900 && nav.classList.contains("is-open")) setNav(false);
    });
  }

  /* ---------- Postopno razkrivanje ---------- */
  var revealItems = doc.querySelectorAll(".reveal, .step");
  if ("IntersectionObserver" in window && revealItems.length) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    revealItems.forEach(function (el, i) {
      el.style.setProperty("--d", (i % 6) * 70 + "ms");
      io.observe(el);
    });
  } else {
    revealItems.forEach(function (el) {
      el.classList.add("is-in");
    });
  }

  /* ---------- Leto v nogi ---------- */
  doc.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* ---------- Galerija: filtri ---------- */
  var chips = doc.querySelectorAll("[data-filter]");
  var galleryItems = doc.querySelectorAll("[data-cat]");
  if (chips.length && galleryItems.length) {
    var applyFilter = function (value) {
      chips.forEach(function (chip) {
        chip.setAttribute("aria-pressed", chip.dataset.filter === value ? "true" : "false");
      });
      galleryItems.forEach(function (item) {
        var show = value === "vse" || item.dataset.cat === value;
        item.hidden = !show;
      });
    };
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        applyFilter(chip.dataset.filter);
      });
    });
  }

  /* ---------- Lightbox ---------- */
  var triggers = Array.prototype.slice.call(doc.querySelectorAll("[data-lightbox]"));
  if (triggers.length && typeof HTMLDialogElement !== "undefined") {
    var current = 0;

    var dialog = doc.createElement("dialog");
    dialog.className = "lightbox";
    dialog.setAttribute("aria-label", "Povečana fotografija");
    dialog.innerHTML =
      '<div class="lightbox-bar">' +
      '<span class="lightbox-count" aria-live="polite"></span>' +
      '<button type="button" class="lightbox-close" aria-label="Zapri">' +
      '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>' +
      "</button></div>" +
      '<div class="lightbox-figure"><img alt=""></div>' +
      '<div class="lightbox-foot">' +
      '<p class="lightbox-caption"></p>' +
      '<div class="lightbox-navs">' +
      '<button type="button" class="lightbox-nav" data-dir="-1" aria-label="Prejšnja fotografija">' +
      '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>' +
      "</button>" +
      '<button type="button" class="lightbox-nav" data-dir="1" aria-label="Naslednja fotografija">' +
      '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>' +
      "</button></div></div>";
    doc.body.appendChild(dialog);

    var lbImg = dialog.querySelector("img");
    var lbCaption = dialog.querySelector(".lightbox-caption");
    var lbCount = dialog.querySelector(".lightbox-count");

    var show = function (index) {
      var visible = triggers.filter(function (t) {
        return !t.closest("[hidden]");
      });
      if (!visible.length) visible = triggers;
      current = (index + visible.length) % visible.length;
      var el = visible[current];
      lbImg.src = el.getAttribute("href");
      lbImg.alt = el.dataset.alt || "";
      lbCaption.textContent = el.dataset.alt || "";
      lbCount.textContent = current + 1 + " / " + visible.length;
    };

    triggers.forEach(function (el, index) {
      el.addEventListener("click", function (e) {
        e.preventDefault();
        current = index;
        show(current);
        dialog.showModal();
      });
    });

    dialog.addEventListener("close", function () {
      lbImg.removeAttribute("src");
    });

    dialog.querySelector(".lightbox-close").addEventListener("click", function () {
      dialog.close();
    });

    dialog.querySelectorAll("[data-dir]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        show(current + parseInt(btn.dataset.dir, 10));
      });
    });

    dialog.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") show(current + 1);
      if (e.key === "ArrowLeft") show(current - 1);
    });

    dialog.addEventListener("click", function (e) {
      if (e.target === dialog) dialog.close();
    });
  }

  /* ---------- Kontaktni obrazec (mailto) ---------- */
  var form = doc.getElementById("contactForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var data = new FormData(form);
      var name = (data.get("ime") || "").toString().trim();
      var phone = (data.get("telefon") || "").toString().trim();
      var service = (data.get("storitev") || "").toString();
      var message = (data.get("sporocilo") || "").toString().trim();
      var to = form.dataset.mailto || "";

      var subject = "Povpraševanje – " + (service || "spletna stran");
      var body =
        "Ime: " +
        name +
        "\nTelefon: " +
        phone +
        "\nStoritev: " +
        service +
        "\n\n" +
        message +
        "\n";

      window.location.href =
        "mailto:" +
        to +
        "?subject=" +
        encodeURIComponent(subject) +
        "&body=" +
        encodeURIComponent(body);
    });
  }
})();
