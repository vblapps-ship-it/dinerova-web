/* Si llegas desde un vídeo o red social con ?utm_source=..., el enlace a Google Play
   conserva ese origen para que Play Console sepa de dónde vienen las instalaciones.
   No usa cookies ni guarda nada: solo lee la dirección de la página actual. */
(function () {
  try {
    var q = new URLSearchParams(location.search);
    var src = q.get("utm_source");
    if (!src) return;
    var clean = function (v) { return (v || "").replace(/[^a-zA-Z0-9_\-.]/g, "").slice(0, 60); };
    var ref = "utm_source=" + clean(src) +
      "&utm_medium=" + (clean(q.get("utm_medium")) || "social") +
      "&utm_campaign=" + (clean(q.get("utm_campaign")) || location.pathname.replace(/^\/|\.html$/g, "") || "index");
    var links = document.querySelectorAll('a[href*="play.google.com/store/apps/details"]');
    for (var i = 0; i < links.length; i++) {
      var u = new URL(links[i].href);
      u.searchParams.set("referrer", ref);
      links[i].href = u.toString();
    }
  } catch (e) { /* si algo falla, el enlace normal sigue funcionando */ }
})();
