/* Advance Checkup — cart (سلة) for the file store (2026-12-31).
   Items live in localStorage; prices shown are display-only — the
   server re-reads every price from the catalog at createOrder and
   again at captureOrder. Checkout = ONE PayPal order for the total;
   capture returns one download link per item (rendered with the
   shared ACShop.deliveryHtml from checkout.js, loaded on demand).
   Guest checkout works; if the buyer is signed in (account.js),
   ACShop.postJson attaches his ID token and the order is linked
   to his account automatically. */
(function () {
  var LANG = (document.documentElement.getAttribute("lang") || "en")
    .toLowerCase().indexOf("ar") === 0 ? "ar" : "en";
  var T = {
    en: {
      empty: "Your cart is empty.",
      total: "Total",
      remove: "Remove",
      note: "One PayPal payment for everything in the cart. Each file gets its own download link (7 days, up to 3 downloads), shown here and emailed to you.",
      added: "Added to cart",
      failed: "Checkout could not be completed. Nothing was charged — please try again.",
      inCart: "In cart"
    },
    ar: {
      empty: "سلتك فارغة.",
      total: "المجموع",
      remove: "إزالة",
      note: "دفعة PayPal واحدة لكل ما في السلة. كل ملف له رابط تنزيل خاص (٧ أيام، لغاية ٣ تنزيلات)، يظهر هنا ويصلك بالإيميل.",
      added: "أُضيف إلى السلة",
      failed: "تعذّر إتمام الدفع. لم يُخصم شيء — حاول مجددًا.",
      inCart: "في السلة"
    }
  }[LANG];
  var KEY = "acCartV1";

  function load() {
    try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; }
  }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(cart)); } catch (e) { /* private mode */ }
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function money(n) { return "$" + Number(n || 0).toFixed(2); }

  var cart = load();
  var drawer, overlay, itemsBox, totalEl, checkoutSlot, confirmSlot, noteEl;

  function count() { return cart.length; }
  function total() { return cart.reduce(function (s, i) { return s + Number(i.price || 0); }, 0); }

  function renderBadges() {
    document.querySelectorAll("[data-ac-cart-count]").forEach(function (el) {
      el.textContent = count();
      el.style.display = count() ? "" : "none";
    });
  }

  function renderItems() {
    if (!itemsBox) return;
    if (!cart.length) {
      itemsBox.innerHTML = '<p class="buy-note">' + T.empty + "</p>";
    } else {
      itemsBox.innerHTML = cart.map(function (i) {
        return '<div class="ac-cart-row"><div class="ac-cart-row-main">' +
          "<strong>" + esc(i.title) + "</strong><span>" + money(i.price) + "</span></div>" +
          '<button type="button" class="btn btn-ghost btn-sm" data-ac-cart-remove="' +
          esc(i.id) + '">' + T.remove + "</button></div>";
      }).join("");
    }
    if (totalEl) totalEl.textContent = money(total());
    if (noteEl) noteEl.textContent = cart.length ? T.note : "";
    renderCheckout();
    renderBadges();
  }

  function loadShop(cb) {
    if (window.ACShop) { cb(); return; }
    var s = document.createElement("script");
    s.src = "/assets/js/checkout.js";
    s.onload = cb;
    s.onerror = function () { if (confirmSlot) confirmSlot.textContent = T.failed; };
    document.head.appendChild(s);
  }

  function renderCheckout() {
    if (!checkoutSlot) return;
    checkoutSlot.innerHTML = "";
    if (!cart.length) return;
    loadShop(function () {
      window.ACShop.ensureSdk(function () {
        if (!window.paypal || !checkoutSlot) return;
        checkoutSlot.innerHTML = "";
        window.paypal.Buttons({
          style: { layout: "vertical", color: "gold", shape: "rect", label: "paypal" },
          createOrder: function () {
            return window.ACShop.postJson("/createOrder", {
              productIds: cart.map(function (i) { return i.id; })
            }).then(function (data) { return data.id; });
          },
          onApprove: function (data) {
            return window.ACShop.postJson("/captureOrder", { orderId: data.orderID })
              .then(function (info) {
                if (info && info.downloadUrl && confirmSlot) {
                  confirmSlot.innerHTML = window.ACShop.deliveryHtml(info);
                  cart = [];
                  save();
                  renderItems();
                } else if (confirmSlot) {
                  confirmSlot.textContent = T.failed;
                }
              })
              .catch(function () { if (confirmSlot) confirmSlot.textContent = T.failed; });
          },
          onError: function () { if (confirmSlot) confirmSlot.textContent = T.failed; }
        }).render(checkoutSlot);
      });
    });
  }

  function openCart() {
    if (!drawer) return;
    drawer.hidden = false;
    if (overlay) overlay.hidden = false;
    document.body.classList.add("ac-cart-open");
    renderItems();
  }
  function closeCart() {
    if (!drawer) return;
    drawer.hidden = true;
    if (overlay) overlay.hidden = true;
    document.body.classList.remove("ac-cart-open");
  }

  function addItem(id, title, price) {
    if (!cart.some(function (i) { return i.id === id; })) {
      cart.push({ id: id, title: title, price: Number(price || 0) });
      save();
    }
    renderBadges();
    openCart();
  }

  document.addEventListener("click", function (e) {
    var add = e.target.closest("[data-ac-add-cart]");
    if (add) {
      addItem(add.getAttribute("data-product"), add.getAttribute("data-title"), add.getAttribute("data-price"));
      return;
    }
    if (e.target.closest("[data-ac-cart-open]")) { openCart(); return; }
    if (e.target.closest("[data-ac-cart-close]")) { closeCart(); return; }
    var rm = e.target.closest("[data-ac-cart-remove]");
    if (rm) {
      var id = rm.getAttribute("data-ac-cart-remove");
      cart = cart.filter(function (i) { return i.id !== id; });
      save();
      renderItems();
    }
  });

  function init() {
    drawer = document.querySelector("[data-ac-cart]");
    overlay = document.querySelector("[data-ac-cart-overlay]");
    if (!drawer) return;
    itemsBox = drawer.querySelector("[data-ac-cart-items]");
    totalEl = drawer.querySelector("[data-ac-cart-total]");
    checkoutSlot = drawer.querySelector("[data-ac-cart-checkout]");
    confirmSlot = drawer.querySelector("[data-ac-cart-confirm]");
    noteEl = drawer.querySelector("[data-ac-cart-note]");
    if (overlay) overlay.addEventListener("click", closeCart);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeCart(); });
    renderItems();
  }

  window.ACCart = { add: addItem, open: openCart, count: count };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else { init(); }
})();
