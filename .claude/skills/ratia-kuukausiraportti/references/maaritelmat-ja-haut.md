# Ratia: määritelmät ja tarkat haut

Määritelmät on sovittu Ratian kanssa 7.12.2026 ja kalibroitu kasvuexcelin loka- ja marraskuun 2026 riveihin. Älä vaihda niitä, vaikka toinen tapa tuntuisi paremmalta. Jos haluat ehdottaa muutosta, kerro siitä tekijälle chatissa.

## Sisällys
1. Connectorit ja tarkistukset
2. Määritelmät
3. Shopify (ShopifyQL GraphQL:n kautta)
4. Meta Ads (CSV)
5. Google Ads (CSV)
6. Klaviyo
7. ClickContext
8. Laskukaavat
9. Kasvuexcelin rakenne ja liitettävä muoto
10. Kalibrointi: tunnetut vertailuarvot

---

## 1. Connectorit ja tarkistukset

| Lähde | Oikea | Tarkistus |
|---|---|---|
| Shopify | `mcp__Shopify__graphql_query` | `shop { name myshopifyDomain }` = `ratia-fi.myshopify.com` |
| Klaviyo | `mcp__Klaviyo_-_Ratia__*` | `get_account_details` → tili `ShZM5W`, organisaatio "Ratia", website `https://www.ratia.com/`, Europe/Helsinki, EUR. Placed Order -metriikka `UGRX5E`. |
| Meta | `mcp__Facebook_Ads_MCP__*` | Mainostili **RATIA Brand** (`283667387`). Marraskuussa 2026 tilin `is_ads_mcp_enabled` oli false, joten data tuli CSV:nä. Tarkista tila joka kuukausi `ads_get_ad_accounts`-kutsulla. |
| Google Ads | ei connectoria | Tekijä antaa Campaign report -CSV:n |
| ClickContext | `mcp__ClickContext_Ratia__*` | Kauppa `ratia-fi.myshopify.com` vastauksen metatiedoissa |

**Väärät connectorit, joita ei saa käyttää Ratialle:**
- `mcp__Klaviyo__*` (yleinen) = Veloide Lifestyle Oy
- `mcp__Klaviyo_-_Velobe__*`, `mcp__Klaviyo_-_Veloide__*`, `mcp__Klaviyo_-_Smooth_Sunday__*`
- `mcp__Klar_MCP__*` = Smooth Sunday
- Muiden asiakkaiden ClickContextit: Aarrelabel, Leijonat Store, Luvby, Rootspet, Veloide, Woofy ja `Hi_engine_-_Smooth_Sunday`
- Meta-tilit Pentik, Roots Pet ym. Vain RATIA Brand kelpaa.

**Shopifyn kaupan tarkistus.**
- Shopify-connector on ollut kerran kytkettynä väärään kauppaan (Smooth Sunday, `ekolla-7787.myshopify.com`).
- Aja siksi `{ shop { name myshopifyDomain } }` **yksinään ennen jokaista Shopify-datahakua**. Älä aja datahakuja samassa erässä tarkistuksen kanssa.
- Lisää `shop { myshopifyDomain }` myös jokaiseen datapyyntöön ja tarkista vastauksen domain ennen lukujen käyttöä. `scripts/tr2csv.py` tekee tämän tarkistuksen automaattisesti.
- Jos domain on väärä, älä käytä dataa. **Älä kutsu `switch-shop`-työkalua itse.** Pyydä tekijää vaihtamaan kauppa ja aja haku uudelleen.

## 2. Määritelmät

| Käsite | Määritelmä |
|---|---|
| B2B | Tilaukset, joilla on tagi `b2b` (= SparkLayer Wholesale -tukkukauppa) |
| B2C | Kaikki muut tilaukset |
| Online myynti (verkkokauppa) | Online Store -kanavan `total_sales` |
| Kassa ja muut kanavat | Kaikki muu kuin Online Store ja b2b, esim. Shop, Draft Orders ja Selleasy |
| Total | Online + B2B + Kassa ja muut |
| Tilaukset | Kaikki tilaukset (B2C + b2b) |
| KA-tilaus (B2C) | `average_order_value WHERE order_tags NOT CONTAINS 'b2b'` |
| Palaavat (B2C) | `returning_customer_rate`, sama rajaus |
| Kävijät, istunnot, konversio | Vain ihmisistunnot (`human_or_bot_session = 'human'`). Konversio = `sessions_that_completed_checkout` ÷ `sessions`. |
| Markkinointi € | Meta + Google, kaikki kampanjat (myös Traffic ja liidikampanjat) |
| Sales by marketing (SBM) | Metan purchase-arvo + Googlen Conv. value |
| Tavoite | Seurataan Online Store -myynnillä |

- **Draft-tilauksista** ei tarvitse huolehtia (Ratia 7.12.2026).
- **0 €:n B2B-siirrot** myymälöihin ja pop up -myymälöihin ovat b2b-tilauksia, joiden `net_sales` on 0. Ne laskevat SparkLayerin raportoitua katetta, joten erota ne katelaskennassa. Analyysi on kuvattu tiedostossa `analyysit.md`.

## 3. Shopify (ShopifyQL GraphQL:n kautta)

Runko (shop-kenttä aina mukana):

```graphql
{ shop { name myshopifyDomain }
  q: shopifyqlQuery(query: "<SHOPIFYQL>") {
    parseErrors
    tableData { columns { name } rows }
  }
}
```

- Useita hakuja voi niputtaa samaan pyyntöön aliaksilla (`q1:`, `q2:` …).
- Päivämäärät kirjoitetaan muodossa `SINCE 2026-11-01 UNTIL 2026-11-30`.
- Tallenna iso tulos tiedostoon ja muunna CSV:ksi: `python3 -I scripts/tr2csv.py <tulos.json> <alias> <out.csv>`.

### 3.1 Kuukausirivin haut (13 kk kerralla: `SINCE <vuosi sitten>-01 UNTIL <raporttikuun loppu> TIMESERIES month`)
```
FROM sales SHOW orders, gross_sales, discounts, returns, net_sales, total_sales, average_order_value, returning_customer_rate, quantity_ordered GROUP BY sales_channel SINCE .. UNTIL .. TIMESERIES month
FROM sales SHOW orders, average_order_value, returning_customer_rate, quantity_ordered, total_sales WHERE order_tags NOT CONTAINS 'b2b' SINCE .. UNTIL .. TIMESERIES month
FROM sales SHOW orders, total_sales, net_sales WHERE order_tags CONTAINS 'b2b' SINCE .. UNTIL .. TIMESERIES month
FROM sessions SHOW online_store_visitors, sessions, sessions_with_cart_additions, sessions_that_reached_checkout, sessions_that_completed_checkout WHERE human_or_bot_session = 'human' SINCE .. UNTIL .. TIMESERIES month
FROM sales SHOW net_sales, cost_of_goods_sold, gross_profit, gross_margin GROUP BY sales_channel SINCE .. UNTIL .. TIMESERIES month
```
- **Kassa ja muut** = kaikkien kanavien `total_sales` − Online Store − b2b.
- Tarkista, että Online + B2B + Kassa ja muut = kaikkien kanavien summa.

### 3.2 Dioihin tarvittavat lisähaut
```
FROM sales SHOW orders, total_sales, discounts WHERE order_tags NOT CONTAINS 'b2b' SINCE .. UNTIL .. TIMESERIES day
FROM sales SHOW net_items_sold, orders, total_sales WHERE sales_channel = 'Online Store' GROUP BY product_title DURING last_month ORDER BY total_sales DESC LIMIT 20
FROM sales SHOW orders, discounts, total_sales WHERE sales_channel = 'Online Store' GROUP BY discount_code SINCE .. UNTIL ..
FROM sessions SHOW sessions, sessions_that_completed_checkout WHERE human_or_bot_session = 'human' GROUP BY referrer_source SINCE .. UNTIL ..
FROM sessions SHOW sessions, sessions_that_completed_checkout WHERE human_or_bot_session = 'human' GROUP BY utm_source, utm_medium SINCE .. UNTIL ..
FROM sessions SHOW sessions, sessions_that_completed_checkout WHERE human_or_bot_session = 'human' GROUP BY session_device_type SINCE .. UNTIL ..
FROM sales SHOW orders, customers, total_sales, average_order_value WHERE sales_channel = 'Online Store' GROUP BY new_or_returning_customer SINCE .. UNTIL ..
FROM sales SHOW orders WHERE order_tags CONTAINS 'b2b' AND total_sales = 0 DURING last_month
```
- Päivittäisestä haussa näkyy kampanjapiikki (FFF, Black Friday). Kampanjan ajankohta tarkistetaan Klaviyon lähetyksistä.
- **Tuotenimet muuttuvat** (esim. "Velour" ja "Frotee" lisättiin nimiin marraskuussa 2026). Käytä raporttikuun nimiä sellaisenaan.
- utm_source-arvot `6803887182122` ja `52541099211926` ovat tunnistamattomia numerotunnisteita (todennäköisesti Meta-kampanjoiden ID:itä, Oletus). Raportoi ne sellaisinaan, älä arvaa nimeä.

### 3.3 Varasto ja ostoskorit
- **Varasto:** GraphQL `productVariants { inventoryQuantity inventoryItem { unitCost { amount } } }` ja ShopifyQL `FROM inventory SHOW ending_inventory_units …`.
- **Ostoskorit:** `ordersCount(query: "created_at:>=.. created_at:<.. channel:web product_id:X product_id:Y", limit: null) { count }` aliaksilla. Esimerkit ja menetelmä ovat tiedostossa `analyysit.md`.

## 4. Meta Ads (CSV)

Meta-connector ei palauttanut RATIA Brand -tilin dataa marraskuussa 2026 (`is_ads_mcp_enabled` false). Jos tilanne on sama, pyydä tekijältä Ads Managerista kolme CSV:tä raporttikuulta:
1. **Kampanjataso**
2. **Mainosjoukkotaso**, mukana Date created
3. **Mainosjoukot päivittäin**, jotta mainosjoukkojen ajojaksot saadaan tarkasti eikä merkintää "* jakso arvioitu" tarvita

Pyydä kaikkiin sarakkeet: kampanjan ja mainosjoukon ID, Amount spent, Purchases, Purchases conversion value, ROAS, CPC (link), CTR (link), Frequency, Adds to cart ja Results.

Laskenta:
- **Meta kulu** = kaikkien kampanjoiden Amount spent (myös Traffic ja liidikampanjat).
- **Metan arvo** = Purchases conversion value kaikista kampanjoista.
- **CPA** lasketaan vain myyntikampanjoista: kulu ÷ ostot.
- Pysäytyssäännöt ja Brancoyn prosessi: Meta-dian toimenpide noudattaa Brancoyn Meta-prosessia.
  - CBO, uudet mainokset packeina, toimivaa mainosta ei pysäytetä.
  - Voittavasta konseptista tehdään 1–6 jatkoversiota, uusia mainoksia vähintään 2 viikossa.
  - Pysäytys 2× ja 3× tavoite-CPA:n säännöillä. **Tavoite-CPA:ta (King Goal) ei ole annettu**, joten älä ehdota mainoksen sulkemista ilman sääntöä.

## 5. Google Ads (CSV)

- Campaign report -CSV: erottimena pilkku, luvut lainausmerkeissä. Käytä "Total: Account" -riviä ja kampanjarivejä.
- **Purchase on ainoa ensisijainen konversiotoiminto**, muut ovat toissijaisia. Conv. value ja Conversions sisältävät vain ensisijaiset.
- Kampanjat: "PMAX kampanja" (30 €/pv) ja "Hakukampanja Ratia" (10 €/pv marraskuusta 2026 alkaen, aiemmin 3 €/pv). Tarkista muutokset CSV:stä joka kuukausi.
- Kirjoita dioihin "Google raportoi X myyntiä" (alustan oma luku), ei "Google tuotti".

## 6. Klaviyo

```
get_flow_report:  conversion_metric_id UGRX5E,
  statistics [recipients, delivered, open_rate, click_rate, conversion_uniques, conversions],
  value_statistics [conversion_value, revenue_per_recipient],
  group_by [flow_id, flow_name],
  timeframe 2026-11-01T00:00+02:00 – 2026-12-01T00:00+02:00 (Helsingin aika, kesäaikana +03:00)
get_campaign_report:  samat asetukset
```

- Raportti rajaa jakson **lähetyspäivän** mukaan, ja myöhemmät tilaukset luetaan lähetykselle. Marraskuun kampanjaraportissa oli 12 joulukuun 1.–5. päivän tilausta (2 937,07 €).
- Raportin `send_time` on UTC. Muunna Helsingin aikaan.
- **B2B-tarkistus:** b2b-tilauksia attribuoituu myös kuluttajakampanjoille (marraskuussa 21 tilausta, 13 318,97 €).
  - Tarkista tilaustasolla: `get_events` metriikalla Placed Order, mukana `include attributions`, ja suodata tagi `b2b`.
  - Raportoi sähköpostin myynti sekä kokonaisena että ilman b2b-osuutta. Flowille ei marraskuussa attribuoitunut yhtään b2b-tilausta.
- Klaviyon `$value` = tilauksen total_price (sis. ALV:n ja toimituksen). Se ei ole sama kuin Shopifyn net sales.
- Yleisö vuonna 2026 on "B | Engaged 180 days" (n. 8 000–9 300 vastaanottajaa per lähetys). Follow-upit lähetetään yleisölle "[Engaged non-openers]".

## 7. ClickContext

- Työkalut:
  - `get_cro_overview`
  - `get_funnel_analysis` (segmentBy `utm_source`, minSessions 100)
  - `get_cart_analysis` (view `abandonment`)
- **Free-plan:** 10.12.2026 alkaen vain viimeiset 7 päivää. Tarkista `get_usage` ennen hakua. Jos kuukausidataa ei saa, jätä ClickContextin luvut pois ja kerro tekijälle.
- Pikselin tilaukset ovat **alaraja**, koska pikselin kattavuus oli marraskuussa mobiilissa 90 % ja desktopissa 65 %. Käytä ClickContextia suhdelukuihin (ostoskorin konversio korikoon mukaan, funneli), älä kuukauden myyntilukuihin.
- Seurantakatko 13.–15.11.2026 koski vain ClickContextia, ei Shopifyta.

## 8. Laskukaavat

| Mittari | Kaava |
|---|---|
| ROAS (markkinointi) | SBM ÷ markkinointi € |
| MER | Online myynti ÷ markkinointi € |
| Kate mainoskulujen jälkeen | Online Storen `gross_profit` − markkinointi € |
| Nollatulos-MER | ≈ (Online Storen total_sales ÷ net_sales) ÷ kateprosentti. Marraskuu 2026: 1,32 ÷ 0,653 ≈ 2,0. MER lasketaan total_salesista (sis. ALV), kate net_salesista. |
| Alustojen osuus | SBM ÷ Online myynti (yli 100 % = alustat raportoivat enemmän kuin kauppa myi) |
| Rajatuotto | Δ Online myynti ÷ Δ markkinointi € (merkitse aina oletukseksi, sesonki selittää suuren osan) |
| Muutos % | (nykyinen − vertailu) ÷ vertailu |

Pyöristys: rahat dioissa k€ ilman desimaaleja tai yhdellä desimaalilla, prosentit yhdellä tai kahdella desimaalilla. Excelissä kaksi desimaalia.

## 9. Kasvuexcelin rakenne ja liitettävä muoto

Tiedosto "Kasvutilastot - RATIA" (.xlsx Google Sheetsissä), välilehti "Analytiikkaluvut". **Etsi rivit otsikoiden perusteella, älä oleta rivinumeroita.** Alla marraskuun 2026 sijainnit.

| Taulukko | Rivit | Sarakkeet |
|---|---|---|
| META | 2025 rivit 2–11, otsikko "2026" rivi 12, 2026 rivit 13– | B kk, C CPC, D CTR, E Klikit, F Käytetty €, G Conv value; budjetti L–M |
| GOOGLE | 2025 rivit 27–36, otsikko rivi 37, 2026 rivit 38– | F Käytetty, G Konversioita, H Conv value |
| VERKKOKAUPPA | otsikko rivi 50, 2025 rivit 52–60, otsikko rivi 61, 2026 rivit 62– (loka 71, marras 72) | ks. alla |
| Tavoite 2025 | alkaa riviltä 75 | Tavoite / Toteuma |
| Tavoite 2026 | noin riviltä 92 | Tavoite / Toteuma |

VERKKOKAUPPA-sarakkeet: B kk, C Kävijämäärä, D Istunnot, E Konversio %, F Tilaukset, G KA-tilaus (B2C), H Palaavat (B2C), I Online myynti, J B2B myynti, K Kassa ja muut kanavat (lisätty 7.12.2026), L Total (kaava; korjattava muotoon `=I+J+K`), M Markkinointi €, N Sales by marketing (kaava META G + GOOGLE H), O ROAS (kaava), P MER (kaava).

**Liitettävä muoto** (C–K, sarkaineroteltu, ei tuhaterotinta eikä €-merkkiä, desimaalipilkku):
```
26450	40860	2,79%	1838	64,29	25,76%	143193,50	40264,87	29,82
```
Anna erikseen META-rivi (CPC, CTR, klikit, kulu, conv value) ja GOOGLE-rivi (kulu, konversiot, conv value). Kaavasarakkeita L ja N–P ei liitetä.

**Excelin tunnetut virheet** (kerro tekijälle, älä korjaa itse):
- Tavoite 2026 -otsikossa lukee 500 000 €, mutta kuukausitavoitteiden summa on 438 000 €.
- "Yhteensä koko vuosi" -rivi näyttää eron, ei toteumaa.
- Total-kaava ei sisällä saraketta K.

## 10. Kalibrointi: tunnetut vertailuarvot

Aja ensin edellinen kuukausi kaikilla hauilla ja vertaa näihin tai `historia.md`:n viimeisimpään riviin. Jos jokin poikkeaa yli 0,5 %, pysähdy ja kysy.

| | Loka 2026 | Marras 2026 |
|---|---|---|
| Kävijät | 15 875 | 26 450 |
| Istunnot | 22 569 | 40 860 |
| Ostoon päättyneet istunnot | 482 | 1 142 |
| Konversio | 2,14 % | 2,79 % |
| Tilaukset | 811 | 1 838 (B2C 1 784, b2b 54) |
| KA (B2C) | 62,94 | 64,29 |
| Palaavat (B2C) | 26,61 % | 25,76 % |
| Online Store | 56 686,04 | 143 193,50 |
| B2B | 28 018,94 | 40 264,87 |
| Kassa ja muut | 100,42 | 29,82 |
| Total | 84 805,40 | 183 488,19 |
| Online Store GP | 28 057,51 (65,7 %) | 70 726,63 (65,3 %) |
| Meta kulu / arvo | 4 333,23 / 22 786,89 | 7 837,32 / 67 000,33 |
| Google kulu / konv. / arvo | 1 003,76 / 247,81 / 19 567,14 | 1 052,84 / 535,40 / 44 688,62 |
| Klaviyo flowt / kampanjat | 16 194,58 / 19 890,51 | 26 270,31 / 43 289,84 |

Aiemmissa excel-riveissä oli Online Store -luvussa mukana kassan ja muiden kanavien myynti (huhti, heinä ja syys 2026). Korjatut luvut ovat tiedostossa `historia.md`.
