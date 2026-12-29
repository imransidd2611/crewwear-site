// Crew Wear Custom Nederland, alle instellingen op één plek.
// Wijzig hier: WhatsApp-nummer, prijzen, kleuren, minimum, levertijd. Geen herbouw nodig.
window.CW_NL = {
  // TODO Imran: vervang door het echte Nederlandse WhatsApp-nummer (alleen cijfers, met landcode).
  whatsapp: "31600000000",
  vatRate: 0.21,
  minimumOrderExVat: 149,
  freeMockupHours: 24,
  deliveryDays: "10 tot 15 werkdagen na goedkeuring van het ontwerp",
  // Prijs per stuk excl. btw, gebaseerd op pakket van 5 stuks met logo voor- en achterkant.
  products: {
    hoodie: { name: "Hoodie", pack5ExVat: 179, gsm: "280 GSM", fabric: "Katoen-polyester fleece", imgFront: "/img-nl/basic-hoodie-front.webp", imgBack: "/img-nl/basic-hoodie-back.webp" },
    shirt:  { name: "shirt", pack5ExVat: 119, gsm: "180 GSM", fabric: "Katoen", imgFront: "/img-nl/basic-shirt-front.webp", imgBack: "/img-nl/basic-shirt-back.webp" },
    polo:   { name: "Polo", pack5ExVat: 149, gsm: "220 GSM", fabric: "Piqué katoen-polyester", imgFront: "/img-nl/sub-polo-front.webp", imgBack: "/img-nl/sub-polo-back.webp" }
  },
  bundles: [
    { name: "5 hoodies met logo", desc: "Vijf hoodies met logo", priceExVat: 179 },
    { name: "5 shirts met logo", desc: "Vijf shirts met logo", priceExVat: 119 },
    { name: "5 polos met logo", desc: "Vijf polos met logo", priceExVat: 149 },
    { name: "5 hoodies volledig bedrukt", desc: "Vijf volledig bedrukte hoodies", priceExVat: 199 },
    { name: "Crewset 5 personen", desc: "Hoodie en shirt per persoon", priceExVat: 279 },
    { name: "Crewset 10 personen", desc: "Hoodie en shirt per persoon", priceExVat: 499 }
  ],
  colours: [
    { name: "Zwart", hex: "#1b1e24" }, { name: "Navy", hex: "#0E1B2C" },
    { name: "Antraciet", hex: "#3a4149" }, { name: "Wit", hex: "#f4f2ec" },
    { name: "Rood", hex: "#a31621" }, { name: "Groen", hex: "#1e5631" },
    { name: "Blauw", hex: "#2F5D8A" }, { name: "Oranje", hex: "#D9480F" }
  ],
  sizes: ["S", "M", "L", "XL", "2XL", "3XL"]
};
