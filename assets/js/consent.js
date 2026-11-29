/* Keramika Alea — upravljanje privolitev (piškotki) */
(function () {
  "use strict";

  var KEY = "alea:consent";
  var VERSION = 1;
  var MAX_AGE = 1000 * 60 * 60 * 24 * 182; // 6 mesecev

  var banner = document.getElementById("cookieBanner");
  var dialog = document.getElementById("consentDialog");
  if (!banner || !dialog) return;

  var externalToggle = document.getElementById("consentExternal");
  var analyticsRow = document.getElementById("consentAnalyticsRow");
  var analyticsToggle = document.getElementById("consentAnalytics");
  var analyticsId = (window.ALEA_CONFIG && window.ALEA_CONFIG.analyticsId) || "";

  if (analyticsRow && analyticsId) analyticsRow.hidden = false;

  /* ---------- Shramba ---------- */
  function read() {
    try {
      var raw = window.localStorage.getItem(KEY);
      if (!raw) return null;
      var data = JSON.parse(raw);
      if (!data || data.v !== VERSION) return null;
      if (!data.ts || Date.now() - data.ts > MAX_AGE) return null;
      return data;
    } catch (err) {
      return null;
    }
  }

  function write(state) {
    try {
      window.localStorage.setItem(KEY, JSON.stringify(state));
    } catch (err) {
      /* zasebni način: nastavitev ne bo shranjena */
    }
  }

  /* ---------- Učinek privolitve ---------- */
  function apply(state) {
    document.documentElement.dataset.consent = state.external ? "external" : "necessary";

    document.querySelectorAll("[data-consent-embed]").forEach(function (box) {
      if (state.external) {
        loadEmbed(box);
      }
    });

    if (state.analytics && analyticsId) loadAnalytics();

    document.dispatchEvent(
      new CustomEvent("alea:consent", { detail: state })
    );
  }

  /* ---------- Zunanje vsebine ---------- */
  function loadEmbed(box) {
    if (box.dataset.loaded === "true") return;
    var src = box.getAttribute("data-src");
    if (!src) return;
    var iframe = document.createElement("iframe");
    iframe.src = src;
    iframe.loading = "lazy";
    iframe.title = box.getAttribute("data-title") || "Zemljevid";
    iframe.referrerPolicy = "no-referrer";
    box.replaceChildren(iframe);
    box.dataset.loaded = "true";
  }

  /* ---------- Analitika (privzeto izklopljena) ---------- */
  function loadAnalytics() {
    if (document.getElementById("alea-analytics")) return;
    var s = document.createElement("script");
    s.id = "alea-analytics";
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(analyticsId);
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () {
      window.dataLayer.push(arguments);
    };
    window.gtag("js", new Date());
    window.gtag("config", analyticsId, { anonymize_ip: true });
  }

  /* ---------- Vmesnik ---------- */
  function hideBanner() {
    banner.hidden = true;
  }

  function showBanner() {
    banner.hidden = false;
  }

  function openDialog() {
    if (typeof dialog.showModal !== "function") return;
    var state = read() || { external: false, analytics: false };
    if (externalToggle) externalToggle.checked = !!state.external;
    if (analyticsToggle) analyticsToggle.checked = !!state.analytics;
    if (!dialog.open) dialog.showModal();
  }

  function save(external, analytics) {
    var state = {
      v: VERSION,
      ts: Date.now(),
      necessary: true,
      external: !!external,
      analytics: !!analytics,
    };
    write(state);
    apply(state);
    hideBanner();
    if (dialog.open) dialog.close();
  }

  function currentAnalytics() {
    return !!(analyticsToggle && analyticsToggle.checked && analyticsId);
  }

  /* ---------- Dogodki ---------- */
  banner.querySelectorAll("[data-consent-choice]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var choice = btn.getAttribute("data-consent-choice");
      if (choice === "all") save(true, true);
      else save(false, false);
    });
  });

  document.querySelectorAll("[data-consent-open]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      openDialog();
    });
  });

  dialog.querySelectorAll("[data-consent-save]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      save(true, true);
    });
  });

  dialog.querySelectorAll("[data-consent-save-necessary]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      save(false, false);
    });
  });

  dialog.querySelectorAll("[data-consent-save-custom]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      save(externalToggle ? externalToggle.checked : false, currentAnalytics());
    });
  });

  dialog.querySelectorAll("[data-consent-close]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      dialog.close();
    });
  });

  dialog.addEventListener("click", function (e) {
    if (e.target === dialog) dialog.close();
  });

  document.querySelectorAll("[data-load-embed]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var box = btn.closest("[data-consent-embed]");
      var state = read();
      if (state && state.external) {
        if (box) loadEmbed(box);
      } else {
        openDialog();
      }
    });
  });

  /* ---------- Zagon ---------- */
  var stored = read();
  if (stored) {
    apply(stored);
  } else {
    window.setTimeout(showBanner, 700);
  }
})();
