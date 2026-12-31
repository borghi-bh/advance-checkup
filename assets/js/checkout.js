/* Advance Checkup — storefront PayPal Checkout (spec §2.2).
   Drop-in for the v2.1 site: load AFTER catalog.js. Renders real
   PayPal Buttons into every [data-ac-buy] container. The amount is
   NEVER set here — createOrder/captureOrder on the server read the
   price from Firestore; this file only carries the product id.

   ================================================================
   CONFIG — the single wiring point (replaces the placeholder that
   main.js carried in v2.1).
   - Client IDs are PUBLIC identifiers (they ship in the SDK URL).
   - Default environment is SANDBOX. Flip AC_PAYPAL_ENV to "live"
     ONLY at the Live switch, after the Sandbox end-to-end gate
     passes (spec §6 Phase 3 → Phase 5).
   - The PayPal SECRET never appears here — it lives only in
     Firebase Secret Manager, server-side.
   ================================================================ */
window.AC_PAYPAL_ENV = "live"; // "sandbox" | "live" — LIVE since stock batch 1 (2026-12-31): the Functions backend runs the Live PayPal app; this site copy is wired to match it.
window.AC_PAYPAL_CLIENT_IDS = {
  sandbox: "BAA69ZIKgduClCtrUFcDBXLMU6SKsEzF-Q1Rmux2ZbLXApc-cK9jI4mY3PT2F5--9LXw5azPZqX42SzzGc",
  live: "BAAFODh9x54s4XjJNwNy_ymT9JZcFpf1kgFTllAszVu3Ujo7t8ZXP4yfiieckzGdXqZQ6A7lMII3MplyHs"
};
window.AC_PAYPAL_CLIENT_ID = window.AC_PAYPAL_CLIENT_IDS[window.AC_PAYPAL_ENV];

/* Base URL of the deployed Cloud Functions (Phase 1 deploy output). */
window.AC_FUNCTIONS_BASE = window.AC_FUNCTIONS_BASE ||
  "https://us-central1-advance-checkup-store.cloudfunctions.net";

(function () {
  var LANG = (document.documentElement.getAttribute("lang") || "en")
    .toLowerCase().indexOf("ar") === 0 ? "ar" : "en";
  var T = {
    en: {
      paid: "Payment confirmed — your file is ready.",
      download: "Download your file",
      expires: "Link expires",
      left: "downloads remaining",
      save: "Save the file now — the link works for 48 hours and 3 downloads.",
      recover: "Lost this page? Recover your link with your PayPal order ID + email below.",
      failed: "Payment could not be completed. Nothing was charged — please try again or use the request form.",
      processing: "Confirming payment…"
    },
    ar: {
      paid: "تم الدفع — ملفك جاهز.",
      download: "نزّل ملفك",
      expires: "ينتهي الرابط",
      left: "تنزيلات متبقية",
      save: "احفظ الملف الآن — الرابط صالح ٤٨ ساعة و٣ تنزيلات.",
      recover: "أضعت هذه الصفحة؟ استرجع رابطك برقم طلب PayPal + بريدك بالأسفل.",
      failed: "تعذّر إتمام الدفع. لم يُخصم شيء — حاول مجددًا أو استخدم نموذج الطلب.",
      processing: "جارٍ تأكيد الدفع…"
    }
  }[LANG];

  function postJson(path, body) {
    return fetch(window.AC_FUNCTIONS_BASE + path, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body || {})
    }).then(function (res) {
      return res.json().then(function (json) {
        if (!res.ok) throw new Error((json && json.error) || ("http_" + res.status));
        return json;
      });
    });
  }

  function renderConfirmation(container, info) {
    var box = container.closest(".card") || container.parentElement;
    var slot = box ? box.querySelector("[data-ac-confirm]") : null;
    if (!slot) {
      slot = document.createElement("div");
      container.appendChild(slot);
    }
    var expires = info.expiresAt ? new Date(info.expiresAt).toLocaleString() : "";
    slot.innerHTML =
      '<div class="confirm-box" role="status">' +
      "<p><strong>" + T.paid + "</strong></p>" +
      '<p><a class="btn" href="' + info.downloadUrl + '">' + T.download + "</a></p>" +
      "<p>" + T.save + "<br>" +
      T.expires + ": " + expires + " · " + info.downloadsLeft + " " + T.left + ".</p>" +
      "<p>" + T.recover + "</p></div>";
    slot.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  function renderError(container) {
    var slot = document.createElement("p");
    slot.className = "buy-note";
    slot.textContent = T.failed;
    container.appendChild(slot);
  }

  function mountButtons(container) {
    var productId = container.getAttribute("data-product");
    if (!productId || !window.paypal) return;
    window.paypal.Buttons({
      style: { layout: "vertical", color: "gold", shape: "rect", label: "paypal" },
      createOrder: function () {
        return postJson("/createOrder", { productId: productId })
          .then(function (data) { return data.id; });
      },
      onApprove: function (data) {
        container.setAttribute("data-state", "processing");
        return postJson("/captureOrder", { orderId: data.orderID })
          .then(function (info) {
            container.setAttribute("data-state", "success");
            if (info && info.downloadUrl) renderConfirmation(container, info);
            else if (info && info.alreadyPaid) renderError(container);
          })
          .catch(function () {
            container.setAttribute("data-state", "default");
            renderError(container);
          });
      },
      onError: function () { renderError(container); }
    }).render(container);
  }

  function init() {
    var containers = document.querySelectorAll("[data-ac-buy]");
    if (!containers.length) return;
    if (document.querySelector('script[data-ac-paypal-sdk]')) {
      containers.forEach(mountButtons);
      return;
    }
    var sdk = document.createElement("script");
    sdk.src = "https://www.paypal.com/sdk/js?client-id=" +
      encodeURIComponent(window.AC_PAYPAL_CLIENT_ID) +
      "&currency=USD&intent=capture";
    sdk.setAttribute("data-ac-paypal-sdk", "1");
    sdk.onload = function () { containers.forEach(mountButtons); };
    document.head.appendChild(sdk);
  }

  /* Order recovery form (spec §3.3): <form data-ac-recover> with
     inputs named orderId + email and a [data-ac-recover-out] slot. */
  function initRecovery() {
    var form = document.querySelector("[data-ac-recover]");
    if (!form) return;
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var out = form.querySelector("[data-ac-recover-out]");
      var orderId = form.querySelector('[name="orderId"]').value.trim();
      var email = form.querySelector('[name="email"]').value.trim();
      postJson("/recoverOrder", { orderId: orderId, email: email })
        .then(function (info) {
          if (out) renderConfirmation(form, info);
        })
        .catch(function () {
          if (out) out.textContent = T.failed;
        });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { init(); initRecovery(); });
  } else {
    init(); initRecovery();
  }
})();
