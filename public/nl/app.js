/* Crew Wear Custom Nederland, winkelwagen, WhatsApp-checkout en digitaal logo ontwerp. Lichtgewicht, alles in de browser. */
(function () {
  var C = window.CW_NL;
  var eur = function (n) { return "€" + n.toFixed(2).replace(".", ","); };
  var waLink = function (text) { return "https://wa.me/" + C.whatsapp + "?text=" + encodeURIComponent(text); };

  /* WhatsApp-knoppen */
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    a.href = waLink(a.getAttribute("data-wa"));
    a.target = "_blank"; a.rel = "noopener";
  });

  /* Mobiel menu */
  var burger = document.querySelector(".burger"), nav = document.querySelector(".nav nav");
  if (burger && nav) burger.addEventListener("click", function () { nav.classList.toggle("open"); });

  /* Winkelwagen */
  var KEY = "cw_nl_cart";
  var cart = [];
  try { cart = JSON.parse(localStorage.getItem(KEY) || "[]"); } catch (e) { cart = []; }
  var save = function () { localStorage.setItem(KEY, JSON.stringify(cart)); renderCart(); };
  var totals = function () {
    var ex = cart.reduce(function (s, i) { return s + i.priceExVat * i.qty; }, 0);
    return { ex: ex, vat: ex * C.vatRate, inc: ex * (1 + C.vatRate) };
  };

  var drawer = document.createElement("div");
  drawer.className = "drawer";
  drawer.innerHTML = '<div class="scrim"></div><div class="panel"><h2>Winkelwagen</h2><div id="cart-items"></div><div id="cart-total"></div>' +
    '<p class="muted" style="margin:14px 0">Bestellen gaat via WhatsApp. Betaling bespreken we daar, geen online checkout.</p>' +
    '<button class="btn wa" id="cart-checkout" style="width:100%;justify-content:center">Bestel via WhatsApp</button>' +
    '<button class="btn ghost" id="cart-close" style="width:100%;justify-content:center;margin-top:10px">Verder kijken</button></div>';
  document.body.appendChild(drawer);
  drawer.querySelector(".scrim").onclick = closeCart;
  drawer.querySelector("#cart-close").onclick = closeCart;
  function openCart() { drawer.classList.add("open"); renderCart(); }
  function closeCart() { drawer.classList.remove("open"); }
  document.querySelectorAll("[data-open-cart]").forEach(function (b) { b.addEventListener("click", openCart); });

  function renderCart() {
    var count = cart.reduce(function (s, i) { return s + i.qty; }, 0);
    document.querySelectorAll(".cart-count").forEach(function (el) { el.textContent = count; });
    var box = drawer.querySelector("#cart-items"), tot = drawer.querySelector("#cart-total");
    if (!cart.length) { box.innerHTML = '<p class="muted">Je winkelwagen is leeg.</p>'; tot.innerHTML = ""; return; }
    box.innerHTML = cart.map(function (i, idx) {
      return '<div class="cart-item"><b>' + i.name + "</b><br>" + i.detail + "<br>" + i.qty + " × " + eur(i.priceExVat) +
        " excl. btw = <b>" + eur(i.priceExVat * i.qty) + '</b><br><button data-del="' + idx + '">Verwijderen</button></div>';
    }).join("");
    box.querySelectorAll("[data-del]").forEach(function (b) {
      b.onclick = function () { cart.splice(+b.getAttribute("data-del"), 1); save(); };
    });
    var t = totals();
    tot.innerHTML = '<div class="price-box"><div class="row"><span>Subtotaal excl. btw</span><span>' + eur(t.ex) + '</span></div>' +
      '<div class="row"><span>Btw 21%</span><span>' + eur(t.vat) + '</span></div>' +
      '<div class="row total"><span>Totaal incl. btw</span><span>' + eur(t.inc) + "</span></div>" +
      (t.ex < C.minimumOrderExVat ? '<p class="warn">Minimumbestelling is ' + eur(C.minimumOrderExVat) + " excl. btw.</p>" : "") + "</div>";
  }
  drawer.querySelector("#cart-checkout").onclick = function () {
    if (!cart.length) return;
    var t = totals();
    var lines = ["Hallo Crew Wear Custom, ik wil graag bestellen:", ""];
    cart.forEach(function (i) {
      lines.push("• " + i.name + ", " + i.detail);
      lines.push("  " + i.qty + " × " + eur(i.priceExVat) + " excl. btw = " + eur(i.priceExVat * i.qty));
      if (i.logo) lines.push("  Logo: " + i.logo);
    });
    lines.push("", "Subtotaal excl. btw: " + eur(t.ex), "Btw 21%: " + eur(t.vat), "Totaal incl. btw: " + eur(t.inc),
      "", "Ik stuur mijn logo mee in dit gesprek voor het gratis digitaal ontwerp binnen 24 uur.");
    window.open(waLink(lines.join("\n")), "_blank");
  };
  window.CW_addToCart = function (item) { cart.push(item); save(); openCart(); };
  renderCart();

  /* Pakketknoppen */
  document.querySelectorAll("[data-bundle]").forEach(function (b) {
    b.addEventListener("click", function () {
      var bundle = C.bundles[+b.getAttribute("data-bundle")];
      window.CW_addToCart({ name: bundle.name, detail: bundle.desc, qty: 1, priceExVat: bundle.priceExVat });
    });
  });

  /* Product foto: voorkant en achterkant, vloeiend wisselen bij hover (desktop) of tik (telefoon) */
  var canHover = window.matchMedia && window.matchMedia("(hover: hover)").matches;
  /* Achterkanten die nog niet bij de voorkant passen (andere bedrijfsnaam): geen hover tot de nieuwe foto er staat. Haal de naam uit deze lijst zodra de achterkant is vervangen. */
  var UNPAIRED = [];
  document.querySelectorAll(".flip").forEach(function (b) {
    var front = b.querySelector("img"), label = b.querySelector("span");
    var backName = (b.getAttribute("data-back") || "").split("/").pop().replace(".webp", "");
    if (UNPAIRED.indexOf(backName) !== -1) {
      var solo = document.createElement("div"); solo.className = "pic";
      b.insertBefore(solo, front); solo.appendChild(front);
      b.removeAttribute("data-back"); b.style.cursor = "default"; label.textContent = "Voorkant"; return;
    }
    var back = front.cloneNode(false);
    back.src = b.getAttribute("data-back"); back.className = "bk"; back.loading = "lazy";
    back.alt = (front.alt || "").replace("voorkant", "achterkant");
    var pic = document.createElement("div"); pic.className = "pic";
    b.insertBefore(pic, front); pic.appendChild(front); pic.appendChild(back);
    var preload = new Image(); preload.src = back.src;
    function set(on) {
      b.classList.toggle("on", on);
      label.textContent = on ? (canHover ? "Achterkant" : "Achterkant · tik voor voorkant") : (canHover ? "Voorkant · beweeg erover voor achterkant" : "Voorkant · tik voor achterkant");
    }
    set(false);
    if (canHover) {
      b.addEventListener("mouseenter", function () { set(true); });
      b.addEventListener("mouseleave", function () { set(false); });
      b.addEventListener("focus", function () { set(true); });
      b.addEventListener("blur", function () { set(false); });
    } else {
      b.addEventListener("click", function () { set(!b.classList.contains("on")); });
    }
  });
  /* Logo-voorbeeld (configurator) */
  var stage = document.getElementById("stage");
  if (!stage) return;
  var state = { product: stage.getAttribute("data-product") || "hoodie", side: "front", colour: C.colours[0], size: "L", qty: 5, logoName: "" };
  var garment = document.getElementById("garment"), logo = document.getElementById("logo-layer");
  var shapes = {
    hoodie: '<path d="M150 40 q50 -34 100 0 l14 44 52 26 26 96 -44 14 -10 -52 v196 H112 V168 l-10 52 -44 -14 26 -96 52 -26 z" fill="FILL"/><path d="M168 46 q32 26 64 0 q-6 34 -32 34 q-26 0 -32 -34" fill="rgba(0,0,0,.18)"/><rect x="150" y="300" width="100" height="52" rx="10" fill="rgba(0,0,0,.14)"/>',
    shirt: '<path d="M150 48 q50 30 100 0 l64 34 30 74 -50 20 -12 -34 v222 H118 V142 l-12 34 -50 -20 30 -74 z" fill="FILL"/><path d="M168 50 q32 24 64 0 q-8 26 -32 26 q-24 0 -32 -26" fill="rgba(0,0,0,.16)"/>',
    polo: '<path d="M150 48 q50 30 100 0 l64 34 30 74 -50 20 -12 -34 v222 H118 V142 l-12 34 -50 -20 30 -74 z" fill="FILL"/><path d="M172 48 l28 34 28 -34 16 12 -44 52 -44 -52 z" fill="rgba(0,0,0,.20)"/><rect x="194" y="104" width="12" height="52" fill="rgba(0,0,0,.14)"/>'
  };
  function drawGarment() {
    garment.innerHTML = shapes[state.product].replace(/FILL/g, state.colour.hex);
    document.getElementById("side-label").textContent = state.side === "front" ? "Voorkant" : "Achterkant";
    document.querySelectorAll(".toggle button").forEach(function (b) {
      b.classList.toggle("on", b.getAttribute("data-side") === state.side);
    });
    /* Standaardpositie: klein op de borst voor, groot op de rug achter */
    if (!logo.dataset.moved) placeLogo();
  }
  function placeLogo() {
    var big = state.side === "back";
    logo.style.width = big ? "42%" : "20%";
    logo.style.left = big ? "29%" : "56%";
    logo.style.top = big ? "30%" : "30%";
    document.getElementById("logo-size").value = big ? 42 : 20;
  }
  document.querySelectorAll(".toggle button").forEach(function (b) {
    b.onclick = function () { state.side = b.getAttribute("data-side"); delete logo.dataset.moved; drawGarment(); };
  });

  /* Product / kleur / maat / aantal */
  var prodSel = document.getElementById("cfg-product");
  Object.keys(C.products).forEach(function (k) {
    var o = document.createElement("option"); o.value = k;
    o.textContent = [C.products[k].name, C.products[k].gsm, C.products[k].fabric].filter(Boolean).join(", ");
    prodSel.appendChild(o);
  });
  prodSel.value = state.product;
  prodSel.onchange = function () { state.product = prodSel.value; drawGarment(); price(); };

  var sw = document.getElementById("cfg-colours");
  C.colours.forEach(function (col, i) {
    var b = document.createElement("button");
    b.className = "swatch" + (i === 0 ? " on" : ""); b.style.background = col.hex; b.title = col.name; b.type = "button";
    b.onclick = function () {
      state.colour = col;
      sw.querySelectorAll(".swatch").forEach(function (s) { s.classList.remove("on"); });
      b.classList.add("on"); document.getElementById("colour-name").textContent = col.name; drawGarment();
    };
    sw.appendChild(b);
  });
  var sz = document.getElementById("cfg-sizes");
  C.sizes.forEach(function (s) {
    var b = document.createElement("button");
    b.className = "chip" + (s === state.size ? " on" : ""); b.textContent = s; b.type = "button";
    b.onclick = function () {
      state.size = s;
      sz.querySelectorAll(".chip").forEach(function (c) { c.classList.remove("on"); });
      b.classList.add("on");
    };
    sz.appendChild(b);
  });
  var qty = document.getElementById("cfg-qty");
  qty.oninput = function () { state.qty = Math.max(1, +qty.value || 1); price(); };

  /* Logo uploaden, slepen en schalen */
  var file = document.getElementById("logo-file");
  document.getElementById("upload-box").onclick = function () { file.click(); };
  file.onchange = function () {
    if (!file.files[0]) return;
    state.logoName = file.files[0].name;
    logo.src = URL.createObjectURL(file.files[0]);
    logo.style.display = "block";
    document.getElementById("upload-text").innerHTML = "<b>" + state.logoName + "</b><br>Sleep het logo op zijn plek. Klik om te vervangen.";
    delete logo.dataset.moved; placeLogo();
  };
  var drag = null;
  logo.addEventListener("pointerdown", function (e) {
    drag = { x: e.clientX, y: e.clientY, left: logo.offsetLeft, top: logo.offsetTop };
    logo.setPointerCapture(e.pointerId); e.preventDefault();
  });
  logo.addEventListener("pointermove", function (e) {
    if (!drag) return;
    var r = stage.getBoundingClientRect();
    logo.style.left = Math.min(92, Math.max(0, (drag.left + e.clientX - drag.x) / r.width * 100)) + "%";
    logo.style.top = Math.min(92, Math.max(0, (drag.top + e.clientY - drag.y) / r.height * 100)) + "%";
    logo.dataset.moved = "1";
  });
  logo.addEventListener("pointerup", function () { drag = null; });
  document.getElementById("logo-size").oninput = function () {
    logo.style.width = this.value + "%"; logo.dataset.moved = "1";
  };

  function price() {
    var p = C.products[state.product];
    var per = p.pack5ExVat / 5, ex = per * state.qty;
    document.getElementById("cfg-price").innerHTML =
      '<div class="row"><span>' + p.name + " × " + state.qty + " (" + eur(per) + ' p.st. excl. btw)</span><span>' + eur(ex) + "</span></div>" +
      '<div class="row"><span>Btw 21%</span><span>' + eur(ex * C.vatRate) + "</span></div>" +
      '<div class="row total"><span>Totaal incl. btw</span><span>' + eur(ex * (1 + C.vatRate)) + "</span></div>" +
      (ex < C.minimumOrderExVat ? '<p class="warn">Minimumbestelling ' + eur(C.minimumOrderExVat) + " excl. btw, voeg stuks toe of kies een pakket.</p>" : "");
    return { per: per, ex: ex };
  }
  document.getElementById("cfg-add").onclick = function () {
    var p = C.products[state.product], pr = price();
    window.CW_addToCart({
      name: p.name + " met logo voor en achter",
      detail: "Kleur " + state.colour.name + ", maat " + state.size + " (matenmix bespreken we op WhatsApp)",
      qty: state.qty, priceExVat: pr.per,
      logo: state.logoName ? state.logoName + " (stuur het bestand mee op WhatsApp)" : "nog aan te leveren op WhatsApp"
    });
  };
  drawGarment(); price();
})();

  var nt=document.querySelector(".notes-toggle");
  if(nt){nt.addEventListener("click",function(){var f=document.querySelector(".notes-field");f.hidden=!f.hidden;nt.setAttribute("aria-expanded",String(!f.hidden));if(!f.hidden){var t=f.querySelector("textarea");if(t)t.focus();}});}
  var df=document.getElementById("design-form");
  if(df){df.addEventListener("submit",function(e){e.preventDefault();var d=new FormData(df);
   var msg="Hallo Crew Wear Custom, ik wil een gratis digitaal ontwerp.\nNaam: "+d.get("naam")+"\nBedrijf: "+d.get("bedrijf")+"\nWhatsApp: "+d.get("whatsapp")+"\nProduct: "+d.get("product")+"\nPloeg: "+(d.get("ploeg")||"")+"\n"+(d.get("bericht")||"");
   window.open("https://wa.me/"+window.CW_NL.whatsapp+"?text="+encodeURIComponent(msg),"_blank");});}
