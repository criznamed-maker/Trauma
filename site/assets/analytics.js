/*
  Google Analytics 4 + Google Ads com Modo de Consentimento v2 e banner LGPD.
  Preencha os IDs abaixo. Com os campos vazios, nada é carregado.
  A personalização de anúncios fica SEMPRE negada (exigência para temas de saúde).
*/
window.ANALYTICS = {
  GA4_ID: "",          // ex.: "G-XXXXXXXXXX"
  ADS_ID: "",          // ex.: "AW-123456789"
  ADS_CONV_LABEL: ""   // rótulo da conversão "Inscrição na lista de espera"
};

(function () {
  var A = window.ANALYTICS;
  window.trackConversion = function () {};
  if (!A.GA4_ID && !A.ADS_ID) return;

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag("consent", "default", {
    ad_storage: "denied", analytics_storage: "denied",
    ad_user_data: "denied", ad_personalization: "denied", wait_for_update: 500
  });
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + (A.GA4_ID || A.ADS_ID);
  document.head.appendChild(s);
  gtag("js", new Date());
  if (A.GA4_ID) gtag("config", A.GA4_ID);
  if (A.ADS_ID) gtag("config", A.ADS_ID);

  window.trackConversion = function () {
    gtag("event", "generate_lead");
    if (A.ADS_ID && A.ADS_CONV_LABEL) gtag("event", "conversion", { send_to: A.ADS_ID + "/" + A.ADS_CONV_LABEL });
  };

  function apply(v) {
    var g = v === "sim" ? "granted" : "denied";
    gtag("consent", "update", { ad_storage: g, analytics_storage: g, ad_user_data: g, ad_personalization: "denied" });
  }
  var saved = null;
  try { saved = localStorage.getItem("consentimento"); } catch (e) {}
  if (saved) { apply(saved); return; }

  function banner() {
    var b = document.createElement("div");
    b.setAttribute("role", "dialog");
    b.setAttribute("aria-label", "Consentimento de cookies");
    b.style.cssText = "position:fixed;left:16px;right:16px;bottom:16px;max-width:560px;margin:0 auto;z-index:50;background:#1f2a44;color:#f3eee6;border-radius:14px;padding:16px 18px;font:14px/1.5 Inter,system-ui,sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.3)";
    var base = location.pathname.indexOf("/conteudos/") > -1 ? "../" : "";
    b.innerHTML = 'Usamos cookies para medir visitas e a eficácia dos anúncios. Não usamos seus dados para personalizar anúncios. <a href="' + base + 'privacidade.html" style="color:#e0a472">Saiba mais</a>' +
      '<div style="display:flex;gap:8px;margin-top:10px;justify-content:flex-end">' +
      '<button data-v="nao" style="background:transparent;color:#f3eee6;border:1px solid #4a5676;border-radius:999px;padding:7px 14px;cursor:pointer;font:inherit">Recusar</button>' +
      '<button data-v="sim" style="background:#d08a52;color:#14171f;border:0;border-radius:999px;padding:7px 14px;cursor:pointer;font:inherit;font-weight:600">Aceitar</button></div>';
    b.addEventListener("click", function (e) {
      var v = e.target.getAttribute && e.target.getAttribute("data-v");
      if (!v) return;
      try { localStorage.setItem("consentimento", v); } catch (err) {}
      apply(v);
      b.remove();
    });
    document.body.appendChild(b);
  }
  if (document.body) banner(); else document.addEventListener("DOMContentLoaded", banner);
})();
