/* Advance Checkup — storefront PayPal Checkout (spec §2.2).
   Renders real PayPal Buttons into every [data-ac-buy] container.
   The amount is NEVER set here — createOrder/captureOrder on the
   server read prices from Firestore; this file only carries product
   ids. Cart checkout lives in cart.js and reuses ACShop.postJson.

   CONFIG — the single wiring point.
   - Client IDs are PUBLIC identifiers (they ship in the SDK URL).
   - AC_PAYPAL_ENV is "live": the Live switch happened 2026-12-31
     (stock batch 1) and the Functions backend runs the Live app.
   - The PayPal SECRET never appears here — it lives only in
     Firebase Secret Manager, server-side.
   - If the buyer is signed in (account.js), the Firebase ID token
     is attached to createOrder so the order links to his account.
     Guest checkout sends no header and works exactly as before.
*/
window.AC_PAYPAL_ENV = "live"; // "sandbox" | "live" — LIVE since stock batch 1 (2026-12-31)
window.AC_PAYPAL_CLIENT_IDS = {
  sandbox: "BAA69ZIKgduClCtrUFcDBXLMU6SKsEzF-Q1Rmux2ZbLXApc-cK9jI4mY3PT2F5--9LXw5azPZqX42SzzGc",
  live: "BAAFODh9x54s4XjJNwNy_ymT9JZcFpf1kgFTllAszVu3Ujo7t8ZXP4yfiieckzGdXqZQ6A7lMII3MplyHs"
};
window.AC_PAYPAL_CLIENT_ID = window.AC_PAYPAL_CLIENT_IDS[window.AC_PAYPAL_ENV];

/* Base URL of the deployed Cloud Functions. */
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
      save: "Save the file now — each link works for 7 days and up to 3 downloads.",
      emailed: "Your download link is on this page — and a copy was also sent to your email.",
      emailedMulti: "Your download links are on this page — and copies were also sent to your email.",
      recover: "Lost this page? Recover your link with your PayPal order ID + email below.",
      failed: "Payment could not be completed. Nothing was charged — please try again or use the request form.",
      processing: "Confirming payment…"
    },
    ar: {
      paid: "تم الدفع — ملفك جاهز.",
      download: "نزّل ملفك",
      expires: "ينتهي الرابط",
      left: "تنزيلات متبقية",
      save: "احفظ الملف الآن — كل رابط صالح ٧ أيام ولغاية ٣ تنزيلات.",
      emailed: "رابط التنزيل موجود في هذه الصفحة — ووصلتك نسخة منه أيضًا على بريدك الإلكتروني.",
      emailedMulti: "روابط التنزيل موجودة في هذه الصفحة — ووصلتك نسخ منها أيضًا على بريدك الإلكتروني.",
      recover: "أضعت هذه الصفحة؟ استرجع رابطك برقم طلب PayPal + بريدك بالأسفل.",
      failed: "تعذّر إتمام الدفع. لم يُخصم شيء — حاول مجددًا أو استخدم نموذج الطلب.",
      processing: "جارٍ تأكيد الدفع…"
    }
  }[LANG];

  function authToken() {
    if (window.ACAccount && typeof window.ACAccount.getIdToken === "function") {
      try { return window.ACAccount.getIdToken(); } catch (e) { /* guest */ }
    }
    return Promise.resolve(null);
  }

  function postJson(path, body) {
    return authToken().then(function (tok) {
      var headers = { "Content-Type": "application/json" };
      if (tok) headers.Authorization = "Bearer " + tok;
      return fetch(window.AC_FUNCTIONS_BASE + path, {
        method: "POST",
        headers: headers,
        body: JSON.stringify(body || {})
      });
    }).then(function (res) {
      return res.json().then(function (json) {
        if (!res.ok) throw new Error((json && json.error) || ("http_" + res.status));
        return json;
      });
    });
  }

  function deliveryHtml(info) {
    var items = (info.items && info.items.length) ? info.items : [info];
    var multi = items.length > 1;
    var links = items.map(function (i) {
      var exp = i.expiresAt ? new Date(i.expiresAt).toLocaleString() : "";
      return '<p><a class="btn" href="' + i.downloadUrl + '">' + T.download +
        (multi && i.title ? " — " + i.title : "") + "</a><br>" +
        T.expires + ": " + exp + " · " + i.downloadsLeft + " " + T.left + ".</p>";
    }).join("");
    return '<div class="confirm-box" role="status">' +
      "<p><strong>" + T.paid + "</strong></p>" + links +
      "<p>" + T.save + "<br>" + (multi ? T.emailedMulti : T.emailed) + "</p>" +
      "<p>" + T.recover + "</p></div>";
  }

  function renderConfirmation(container, info) {
    var box = container.closest(".card") || container.parentElement;
    var slot = box ? box.querySelector("[data-ac-confirm]") : null;
    if (!slot) {
      slot = document.createElement("div");
      container.appendChild(slot);
    }
    slot.innerHTML = deliveryHtml(info);
    slot.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  function renderError(container) {
    var slot = document.createElement("p");
    slot.className = "buy-note";
    slot.textContent = T.failed;
    container.appendChild(slot);
  }

  function ensureSdk(cb) {
    if (window.paypal) { cb(); return; }
    if (document.querySelector('script[data-ac-paypal-sdk]')) {
      var wait = setInterval(function () {
        if (window.paypal) { clearInterval(wait); cb(); }
      }, 150);
      return;
    }
    var sdk = document.createElement("script");
    sdk.src = "https://www.paypal.com/sdk/js?client-id=" +
      encodeURIComponent(window.AC_PAYPAL_CLIENT_ID) +
      "&currency=USD&intent=capture";
    sdk.setAttribute("data-ac-paypal-sdk", "1");
    sdk.onload = cb;
    document.head.appendChild(sdk);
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
    ensureSdk(function () { containers.forEach(mountButtons); });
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

  /* Shared surface for cart.js. */
  window.ACShop = {
    postJson: postJson,
    ensureSdk: ensureSdk,
    deliveryHtml: deliveryHtml,
    T: T,
    lang: LANG
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { init(); initRecovery(); });
  } else {
    init(); initRecovery();
  }
})();
