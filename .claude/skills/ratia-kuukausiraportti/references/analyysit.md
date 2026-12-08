# Ratia: varasto-, ostoskori- ja palautusanalyysit

Nämä analyysit tuovat raporttiin lisäarvoa, jota kasvuexcel ei näytä (pakan diat stock ja baskets sekä keskusteltavaa). Marraskuun 2026 skriptit oli sidottu sen kuun datadumppeihin, joten tässä on menetelmät. Kirjoita kuukauden skriptit työkansioon niiden pohjalta.

Yleiset säännöt:
- Kaikki haut tehdään Ratian kaupasta (`ratia-fi.myshopify.com`), ja domain tarkistetaan.
- Laskelmat, joissa on arvioita (kysyntä, menetetty myynti, täydennystarve), merkitään sanalla **Oletus**. Niistä annetaan vaihteluväli, ei yhtä tarkkaa lukua.
- Kerro chatissa, mitä rajattiin pois ja miksi. Dioihin tulee vain lopputulos ja lähderivi.
- Tuotenimet kirjoitetaan tarkasti, kuten Shopifyssa (esim. "Pisara Tunika 3/4 hiha City Blossom, Musta").
- Alla olevat ShopifyQL-haut ovat runkoja. Jos haku palauttaa `parseErrors`, tarkista kenttien nimet (`mcp__Shopify__search_docs_chunks` tai `graphql_schema`) ja korjaa haku. Älä arvaa lukuja.

## Sisällys
1. 0 €:n B2B-siirrot
2. Seisova varasto
3. Loppuneet tuotteet ja menetetty myynti
4. Täydennystarve
5. Palautukset
6. Ostoskorit
7. Hankintahintojen laatu

---

## 1. 0 €:n B2B-siirrot

Ratia siirtää tuotteita omiin myymälöihin ja pop up -myymälöihin b2b-tagilla merkityillä tilauksilla, joiden hinta on 0 €. Ne näkyvät SparkLayer Wholesale- ja Draft Orders -kanavissa.

- **Tunnistus:** tilausrivi, jossa `orders = 1`, `net_sales = 0` ja `gross_sales > 0`. Haku: `FROM sales SHOW orders, gross_sales, net_sales, net_items_sold, cost_of_goods_sold WHERE sales_channel = 'SparkLayer Wholesale' OR sales_channel = 'Draft Orders' GROUP BY order_name, day …`.
- **Vaikutus:** siirtojen COGS laskee SparkLayerin raportoitua katetta. Marraskuussa 2026 9 tilausta, 871 kpl ja COGS 11 239 €. Kate ilman niitä oli 37,4 %, raportoitu 9,3 %.
- **Kysyntälaskelmissa** siirrot vähennetään tuotteen myynnistä, koska ne eivät ole kuluttajakysyntää.
- Kerro tekijälle, ja kysy Ratialta, miten siirrot halutaan raportoida (avoin kysymys).

## 2. Seisova varasto

- **Data:** varasto (on hand) ja hankintahinta variantin tasolla raporttipäivältä. GraphQL `inventoryQuantity` ja `inventoryItem.unitCost` tai ShopifyQL inventory (`ending_inventory_units`).
- **Arvo** = kappaleet × hankintahinta (alv 0). Marraskuussa 2026: 473 825 €, 511 tuotetta.
- **Riittävyys (kk)** = varasto ÷ (12 kk myynti kaikista kanavista ÷ 12). Myynnistä vähennetään 0 €:n siirrot ja kertaluonteiset suurtilaukset (yksi maksettu rivi ≥ 30 kpl ja ≥ 40 % tuotteen 12 kk kysynnästä).
- **Rajaukset:**
  - lahjakortti
  - tuotteet, jotka on luotu tai julkaistu uudelleen alle 2 kk sitten (riittävyyttä ei voi vielä arvioida)
  - tuotteet, joita ei ole myyty 12 kuukauteen, raportoidaan erikseen (kuollut varasto)
- **Yli tarpeen** = varasto − 12 kk tarve, kun riittävyys on yli 12 kk. Marraskuussa noin 295 k€, ja 80 % arvosta oli tuotteissa, joiden varasto riittää yli 12 kk.
- **Dia (stock):** suurimmat erät euroina, riittävyys kuukausina, ja toimenpide tekstinä (esim. outlet, nippu, sisäänheittotuote). Lähderivi: "Shopify, varasto <pv> hankintahinnoin (alv 0) · riittää = varasto ÷ kuukausimyynti 12 kk".

## 3. Loppuneet tuotteet ja menetetty myynti

- **Tunnistus:** myydyimpien tuotteiden varianttien varasto raporttipäivältä ja kuun puolivälistä. Koot, jotka ovat 0, ja päivä, jolloin koko loppui (päivittäinen myynti ja varastoliike).
- **Menetetty myynti (Oletus):**
  - Odotettu myynti = tuotteen osuus kaupan Online Store -kappaleista vertailujaksolla × kaupan kappaleet jaksolla, jona koko oli loppu.
  - Menetetty = max(0, odotettu − toteutunut).
  - Vertailujakso on yleensä kuun alku ennen kampanjaa. Lanseerauspiikissä (kuten City Blossom 6.–16.11.2026) käytä kampanjajaksoa ja alarajana puolta.
  - Euroiksi: kpl × hinta ÷ 1,255 (alv 0, ennen alennuksia). Anna väli: alaraja 50 % ylärajasta.
- Älä esitä menetettyä myyntiä mitattuna lukuna. Dioihin vain "noin X–Y k€ (Oletus)" tai pelkkä havainto koon loppumisesta.

## 4. Täydennystarve

- **Joulukysyntä 8.–31.12.** = viime vuoden joulukuun myynti × 8.–31.12. osuus viime vuoden joulukuusta (2025: (1 518 + 2 100) ÷ (2 100 + 2 983) ≈ 0,71, Online Store + SparkLayer), jos tuotteella oli viime joulukuussa vähintään 30 kpl. Muuten marraskuun myynti × 24/30.
- **Tammikuu** = viime vuoden tammikuun myynti (ilman 0 €:n siirtoja ja suurtilauksia). Uutuuksille marraskuu × 785/1 586 (viime vuoden Online Storen tammi/marras-suhde, Oletus).
- **Variantin osuus** = variantin 12 kk myyntiosuus. Jos tuotteen 12 kk myynti on alle 20 kpl, käytetään marraskuun osuutta.
- **Vaje** = max(0, kysyntä − varasto) variantin tasolla, eurot hankintahinnoin.
- Tulos annetaan tekijälle variantteittain (CSV) ja diaan tuotteittain. Marraskuun 2026 ehdotus oli 1 361 kpl / 15 252 €. Lokakuun ehdotusta (noin 18 077 €) ei toteutettu.
- Käyttäjä 7.12.2026: "ei tarvitse puuttua tehtiinkö täydennykset". Kerro tulos neutraalisti, älä moiti.

## 5. Palautukset

- **Data:** `FROM sales SHOW quantity_ordered, quantity_returned, gross_sales, discounts, returns WHERE sales_channel = 'Online Store' GROUP BY product_title SINCE <12 kk> UNTIL <raporttikuun loppu>`.
- **Kaupan taso:** palautetut ÷ tilatut kappaleet. 12 kk marraskuuhun 2026: 1 516 / 15 125 = 10,0 %.
- **Poikkeavat tuotteet:** z-testi kaupan keskiarvoon, z = (p_tuote − p) ÷ √(p(1−p)/n). Korkea, kun z ≥ 2,5 ja tilattuja vähintään 20 kpl. Matala, kun tilattuja vähintään 60 kpl ja palautuksia enintään 3 %.
- **Tuoteryhmät** nimen perusteella (mekot, housut ja hameet, kylpytakit, pyjamat ja yöasut, tunikat, paidat, pyyhkeet).
- **Kuukausi:** palautus kirjautuu palautuspäivälle, joten tuore kuukausi näyttää matalalta. Tammikuussa 2026 palautukset olivat 17,0 %, joten tammikuussa 2027 on odotettavissa piikki.

## 6. Ostoskorit

**Shopify (12 kk verkkotilaukset):**
- Kaikki: `ordersCount(query: "created_at:>=<alku> created_at:<<loppu> channel:web", limit: null) { count }`.
- Yhden kappaleen tilaukset: lisää `subtotal_line_items_quantity:1`.
- Tuote A: `product_id:A`. Pari: `product_id:A product_id:B`. A ilman muita päätuotteita: `product_id:A -product_id:B -product_id:C …`.
- Niputa kyselyt aliaksilla yhteen GraphQL-pyyntöön (`totP1`, `noP1`, `q1P1` …) ja lisää mukaan `shop { myshopifyDomain }`.
- Tulos 12/2025–11/2026: 9 321 verkkotilausta, joista 58,4 % oli yhden kappaleen tilauksia.

**ClickContext (raporttikuu):**
- Työkalu `get_cart_analysis`, view `abandonment`. Ostoskorin konversio korikoon mukaan: marraskuussa 2026 kokonaisuutena 40,15 %, 1 tuote 34,7 %, 2 tuotetta 47,3 % ja 3+ tuotetta 49,4 %.
- Free-plan rajoittaa dataa 10.12.2026 alkaen. Jos kuukauden dataa ei saa, jätä ClickContextin osuus pois.

**Dia (baskets):** "Joka toinen tilaus on yksi tuote, mutta useamman tuotteen ostoskori konvertoi paremmin". Toimenpiteenä nipputarjous tai ilmaisen toimituksen raja, joka ohjaa toiseen tuotteeseen. Kirjoita "ostoskorin konversio", ei "korin valmistuminen".

## 7. Hankintahintojen laatu

Katelaskelmat ja varastoarvo ovat vain niin hyviä kuin hankintahinnat. Tarkista joka kuukausi:
- tuotteet, joiden hankintahinta on 0 € tai puuttuu (marraskuussa Beatrice Mekko Klassikkoraita ja viisi uutta kylpytakkivarianttia)
- epätavallisen matalat suhteet hankintahinnan ja myyntihinnan välillä (Kaari-mallisto noin 15 %: sisältääkö hinta rahdin, tullin ja pakkauksen?)

Kerro puutteet tekijälle chatissa. `gross_margin`-kattavuus näkyy Shopifyn kate-haussa.
