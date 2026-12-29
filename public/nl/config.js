// Crew Wear Custom Nederland — alle instellingen op één plek.
// Wijzig hier: WhatsApp-nummer, prijzen, kleuren, minimum, levertijd. Geen herbouw nodig.
window.CW_NL = {
  // TODO Imran: vervang door het echte Nederlandse WhatsApp-nummer (alleen cijfers, met landcode).
  whatsapp: "31600000000",
  vatRate: 0.21,
  minimumOrderExVat: 149,
  freeMockupHours: 24,
  deliveryDays: "10–15 werkdagen na goedkeuring van het ontwerp",
  // Prijs per stuk excl. btw, gebaseerd op pakket van 5 stuks met logo voor- en achterkant.
  products: {
    hoodie: { name: "Hoodie", pack5ExVat: 179, gsm: "280 GSM", fabric: "Katoen-polyester fleece", imgFront: "/img/fleece-front.webp", imgBack: "/img/fleece-back.webp" },
    shirt:  { name: "T-shirt", pack5ExVat: 119, gsm: "180 GSM", fabric: "Katoen", imgFront: "/img/tee-front.webp", imgBack: "/img/tee-back.webp" },
    polo:   { name: "Polo", pack5ExVat: 149, gsm: "220 GSM", fabric: "Piqué katoen-polyester", imgFront: "/img/polo-front.webp", imgBack: "/img/polo-back.webp" }
  },
  bundles: [
    { name: "Crewset 5 personen", desc: "Hoodie + T-shirt per persoon, logo voor en achter", priceExVat: 279 },
    { name: "Crewset 10 personen", desc: "Hoodie + T-shirt per persoon, logo voor en achter", priceExVat: 499 }
  ],
  colours: [
    { name: "Zwart", hex: "#1b1e24" }, { name: "Navy", hex: "#0E1B2C" },
    { name: "Antraciet", hex: "#3a4149" }, { name: "Wit", hex: "#f4f2ec" },
    { name: "Rood", hex: "#a31621" }, { name: "Groen", hex: "#1e5631" },
    { name: "Blauw", hex: "#2F5D8A" }, { name: "Oranje", hex: "#D9480F" }
  ],
  sizes: ["S", "M", "L", "XL", "2XL", "3XL"]
};
