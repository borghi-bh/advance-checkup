/* Advance Checkup — OPTIONAL customer accounts (2026-12-31).
   Firebase Auth (email+password or Google) for CUSTOMERS only.
   An account is a convenience: it links orders to the buyer (uid
   sent with createOrder) and gives him an account page with his
   orders + download links. It grants NO admin anything — the admin
   panel stays behind its own allowlist, untouched by this file.
   Guest checkout never depends on this file loading.

   Data rules (firestore.rules): a customer reads/writes ONLY
   customers/{his uid}; he reads ONLY orders whose uid == his uid.
   Download links are re-served through the existing recoverOrder
   endpoint (order id + payer email) — tokens rotate, limits hold. */
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.5/firebase-app.js";
import {
  getAuth, onAuthStateChanged, signInWithEmailAndPassword,
  createUserWithEmailAndPassword, updateProfile, signInWithPopup,
  GoogleAuthProvider, signOut
} from "https://www.gstatic.com/firebasejs/10.12.5/firebase-auth.js";
import {
  getFirestore, doc, setDoc, getDoc, collection, query, where,
  limit, getDocs, serverTimestamp
} from "https://www.gstatic.com/firebasejs/10.12.5/firebase-firestore.js";

/* Public web config (not a secret — access is governed by rules). */
const firebaseConfig = {
  apiKey: "AIzaSyDySIeUHIwMhBCvA7lsiGTZcz0vd42kvLc",
  authDomain: "advance-checkup-store.firebaseapp.com",
  projectId: "advance-checkup-store",
  storageBucket: "advance-checkup-store.firebasestorage.app",
  messagingSenderId: "651767067817",
  appId: "1:651767067817:web:92ea284ebceea0db0725b8"
};
const FUNCTIONS_BASE = window.AC_FUNCTIONS_BASE ||
  "https://us-central1-advance-checkup-store.cloudfunctions.net";
const LANG = (document.documentElement.getAttribute("lang") || "en")
  .toLowerCase().indexOf("ar") === 0 ? "ar" : "en";
const T = {
  en: {
    account: "My Account", signIn: "Sign in", create: "Create an account",
    name: "Name", email: "Email", password: "Password",
    google: "Continue with Google", signOut: "Sign out",
    guest: "Accounts are optional — you can always check out as a guest. An account keeps your orders and download links in one place.",
    myOrders: "My orders", noOrders: "No orders yet.",
    profile: "Profile", save: "Save", saved: "Saved.",
    getLinks: "Get download links", paid: "Paid", pending: "Pending",
    refunded: "Refunded", flagged: "Under review",
    expires: "Links valid until", left: "downloads left",
    recoverHint: "Recovery needs the email you paid with at PayPal — it must match this order's payer email.",
    working: "Working…", haveAccount: "Already have an account? Sign in above.",
    newHere: "New here? Create an account (name, email, password — nothing else)."
  },
  ar: {
    account: "حسابي", signIn: "تسجيل الدخول", create: "إنشاء حساب",
    name: "الاسم", email: "البريد الإلكتروني", password: "كلمة المرور",
    google: "المتابعة مع Google", signOut: "تسجيل الخروج",
    guest: "الحساب اختياري — تقدر دائمًا تدفع كضيف. الحساب يجمع طلباتك وروابط تنزيلك في مكان واحد.",
    myOrders: "طلباتي", noOrders: "لا طلبات بعد.",
    profile: "الملف الشخصي", save: "حفظ", saved: "تم الحفظ.",
    getLinks: "احصل على روابط التنزيل", paid: "مدفوع", pending: "قيد الانتظار",
    refunded: "مُسترجع", flagged: "قيد المراجعة",
    expires: "الروابط صالحة حتى", left: "تنزيلات متبقية",
    recoverHint: "الاسترجاع يحتاج البريد الذي دفعت به في PayPal — لازم يطابق بريد الدافع لهذا الطلب.",
    working: "جارٍ العمل…", haveAccount: "عندك حساب؟ سجّل دخولك فوق.",
    newHere: "جديد هنا؟ أنشئ حسابًا (الاسم والبريد وكلمة المرور — لا شيء آخر)."
  }
}[LANG];

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);

let currentUser = null;
let resolveReady;
const ready = new Promise((r) => { resolveReady = r; });

window.ACAccount = {
  get user() { return currentUser; },
  getIdToken: async function () {
    await ready;
    if (!currentUser) return null;
    try { return await currentUser.getIdToken(); } catch (e) { return null; }
  }
};

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
  });
}

onAuthStateChanged(auth, async (user) => {
  currentUser = user;
  resolveReady();
  document.querySelectorAll("[data-ac-account-link]").forEach((a) => {
    /* Header account control is icon-only (2027-01-01 redesign): reflect the
       sign-in state in the accessible label + a signed-in style, never by
       replacing the icon with text. */
    const label = user ? (user.displayName || user.email || T.account) : T.account;
    a.title = label;
    a.setAttribute("aria-label", label);
    a.classList.toggle("is-signed-in", !!user);
  });
  const root = document.getElementById("ac-account-root");
  if (root) renderAccountPage(root);
});

async function saveCustomerDoc(user, name) {
  try {
    await setDoc(doc(db, "customers", user.uid), {
      name: name || user.displayName || "",
      email: user.email || "",
      updatedAt: serverTimestamp()
    }, { merge: true });
  } catch (e) { /* profile doc is best-effort */ }
}

function orderStatusLabel(s) {
  return { PAID: T.paid, CREATED: T.pending, REFUNDED: T.refunded, FLAGGED: T.flagged }[s] || s;
}

function orderCard(o) {
  const d = o.data();
  const items = (d.items && d.items.length)
    ? d.items
    : [{ productId: d.productId, title: null, price: d.amount }];
  const when = d.createdAt && d.createdAt.toDate ? d.createdAt.toDate().toLocaleString() : "";
  const rows = items.map((i) => {
    let meta = "";
    if (d.status === "PAID" && d.tokenIssuedAt && d.tokenIssuedAt.toMillis) {
      const exp = new Date(d.tokenIssuedAt.toMillis() + 7 * 24 * 3600 * 1000);
      const used = (d.deliveries && d.deliveries[i.productId])
        ? (d.deliveries[i.productId].downloadCount || 0)
        : (d.downloadCount || 0);
      meta = "<br><small>" + T.expires + " " + exp.toLocaleString() + " · " +
        Math.max(0, 3 - used) + " " + T.left + "</small>";
    }
    return "<li><strong>" + esc(i.title || ("Calibration File: " + i.productId)) + "</strong>" + meta + "</li>";
  }).join("");
  const linksBtn = d.status === "PAID"
    ? '<p><button type="button" class="btn btn-ghost btn-sm" data-ac-order-links="' +
      esc(o.id) + '">' + T.getLinks + '</button></p><div data-ac-order-out></div>'
    : "";
  return '<article class="card"><h3>' + esc(o.id) + "</h3>" +
    "<p><small>" + esc(when) + " · $" + esc(d.amount || "") + " · " +
    esc(orderStatusLabel(d.status)) + "</small></p>" +
    "<ul>" + rows + "</ul>" + linksBtn + "</article>";
}

async function renderAccountPage(root) {
  if (!currentUser) {
    root.innerHTML =
      '<div class="grid grid-2">' +
      '<div class="note-box"><h3>' + T.signIn + '</h3>' +
      '<form data-ac-signin><p><label>' + T.email + '<br><input name="email" type="email" required style="width:100%"></label></p>' +
      '<p><label>' + T.password + '<br><input name="password" type="password" required style="width:100%"></label></p>' +
      '<p><button class="btn" type="submit">' + T.signIn + '</button> ' +
      '<button class="btn btn-ghost" type="button" data-ac-google>' + T.google + '</button></p>' +
      '<p class="buy-note" data-ac-auth-msg></p></form></div>' +
      '<div class="note-box"><h3>' + T.create + '</h3><p>' + T.newHere + '</p>' +
      '<form data-ac-signup><p><label>' + T.name + '<br><input name="name" required style="width:100%"></label></p>' +
      '<p><label>' + T.email + '<br><input name="email" type="email" required style="width:100%"></label></p>' +
      '<p><label>' + T.password + '<br><input name="password" type="password" required minlength="6" style="width:100%"></label></p>' +
      '<p><button class="btn" type="submit">' + T.create + '</button> ' +
      '<button class="btn btn-ghost" type="button" data-ac-google>' + T.google + '</button></p>' +
      '<p class="buy-note" data-ac-auth-msg></p></form></div></div>' +
      '<p class="buy-note" style="margin-top:14px">' + T.guest + "</p>";
    wireAuthForms(root);
    return;
  }
  const user = currentUser;
  let profile = {};
  try {
    const snap = await getDoc(doc(db, "customers", user.uid));
    if (snap.exists()) profile = snap.data();
  } catch (e) { /* ignore */ }
  root.innerHTML =
    '<div class="note-box"><h3>' + T.profile + "</h3>" +
    '<form data-ac-profile><p><label>' + T.name + '<br><input name="name" value="' +
    esc(profile.name || user.displayName || "") + '" style="width:100%"></label></p>' +
    "<p><label>" + T.email + '<br><input value="' + esc(user.email || "") + '" disabled style="width:100%"></label></p>' +
    '<p><button class="btn btn-sm" type="submit">' + T.save + '</button> ' +
    '<button class="btn btn-ghost btn-sm" type="button" data-ac-signout>' + T.signOut + '</button> ' +
    '<span class="buy-note" data-ac-profile-msg></span></p></form></div>' +
    '<div class="section-head" style="margin-top:30px"><h2>' + T.myOrders + '</h2></div>' +
    '<div class="grid grid-2" data-ac-orders><p>' + T.working + "</p></div>";
  root.querySelector("[data-ac-signout]").addEventListener("click", () => signOut(auth));
  root.querySelector("[data-ac-profile]").addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const name = ev.target.querySelector('[name="name"]').value.trim();
    await saveCustomerDoc(user, name);
    const msg = root.querySelector("[data-ac-profile-msg]");
    if (msg) msg.textContent = T.saved;
  });
  const ordersBox = root.querySelector("[data-ac-orders]");
  try {
    const q = query(collection(db, "orders"), where("uid", "==", user.uid), limit(50));
    const snap = await getDocs(q);
    const docs = snap.docs.slice().sort((a, b) => {
      const am = a.data().createdAt && a.data().createdAt.toMillis ? a.data().createdAt.toMillis() : 0;
      const bm = b.data().createdAt && b.data().createdAt.toMillis ? b.data().createdAt.toMillis() : 0;
      return bm - am;
    });
    ordersBox.innerHTML = docs.length
      ? docs.map(orderCard).join("")
      : '<p class="buy-note">' + T.noOrders + "</p>";
    ordersBox.querySelectorAll("[data-ac-order-links]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const card = btn.closest(".card");
        const out = card ? card.querySelector("[data-ac-order-out]") : null;
        if (!out) return;
        out.textContent = T.working;
        try {
          const res = await fetch(FUNCTIONS_BASE + "/recoverOrder", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ orderId: btn.getAttribute("data-ac-order-links"), email: user.email })
          });
          const info = await res.json();
          if (!res.ok) throw new Error("recover_failed");
          const items = (info.items && info.items.length) ? info.items : [info];
          out.innerHTML = items.map((i) =>
            '<p><a class="btn btn-sm" href="' + i.downloadUrl + '">' +
            esc(i.title || i.productId || "Download") + "</a> <small>" +
            (i.downloadsLeft != null ? i.downloadsLeft + " " + T.left : "") + "</small></p>"
          ).join("");
        } catch (e) {
          out.innerHTML = '<p class="buy-note">' + T.recoverHint + "</p>";
        }
      });
    });
  } catch (e) {
    ordersBox.innerHTML = '<p class="buy-note">' + T.noOrders + "</p>";
  }
}

function wireAuthForms(root) {
  const msg = (form, text) => {
    const m = form.querySelector("[data-ac-auth-msg]");
    if (m) m.textContent = text;
  };
  root.querySelectorAll("[data-ac-google]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      try {
        const cred = await signInWithPopup(auth, new GoogleAuthProvider());
        await saveCustomerDoc(cred.user, cred.user.displayName || "");
      } catch (e) { /* popup closed etc. — stay on the form */ }
    });
  });
  const si = root.querySelector("[data-ac-signin]");
  if (si) si.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    try {
      await signInWithEmailAndPassword(auth,
        si.querySelector('[name="email"]').value.trim(),
        si.querySelector('[name="password"]').value);
    } catch (e) { msg(si, e.message || "Error"); }
  });
  const su = root.querySelector("[data-ac-signup]");
  if (su) su.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    try {
      const name = su.querySelector('[name="name"]').value.trim();
      const cred = await createUserWithEmailAndPassword(auth,
        su.querySelector('[name="email"]').value.trim(),
        su.querySelector('[name="password"]').value);
      try { await updateProfile(cred.user, { displayName: name }); } catch (e) { /* optional */ }
      await saveCustomerDoc(cred.user, name);
    } catch (e) { msg(su, e.message || "Error"); }
  });
}
