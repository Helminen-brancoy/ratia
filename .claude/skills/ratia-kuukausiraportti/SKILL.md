---
name: ratia-kuukausiraportti
description: Ratia-asiakkaan (ratia.com, ratia-fi.myshopify.com) kuukausiraportti alusta loppuun. Täyttää kasvuexcelin kuukausirivin (verkkokauppa, B2B = tagi b2b, kassa ja muut), META- ja GOOGLE-rivit, tavoitteen toteuman ja kommentit Shopify-, Meta-, Google Ads-, Klaviyo- ja ClickContext-datasta Ratialle sovituilla määritelmillä. Tekee varasto-, palautus- ja ostoskorianalyysit ja rakentaa Brancoy-ilmeisen 14 dian Slides-pakan palaveriin. Käytä tätä aina, kun pyydetään Ratialle kuukausiraporttia, kuukausikatsausta, kasvuexcelin riviä tai palaveripakkaa, esim. "joulukuun raportti ratialle", "tee ratia raportti", "Ratia kasvuexcel", "copypaste kasvuexceliin ratia" tai "miten Ratialla meni viime kuussa", vaikka sanaa kuukausiraportti ei käytettäisi. Ratialla tämä korvaa yleisen shopify-monthly-report-skillin ja kuukausiraportti-promptin, koska Ratialla on oma excel, omat määritelmät, oma pakkapohja ja tallennettu historia.
---

# Ratia-kuukausiraportti

Raportti tehdään kahdessa vaiheessa. **Vaihe 1** tuottaa kasvuexcelin rivit, tavoitteen toteuman, kommentit ja analyysit. **Vaihe 2** rakentaa palaverissa esitettävän pakan. Pysähdy vaiheiden välissä ja odota tekijän hyväksyntää: luvut tarkistetaan ennen kuin niistä tehdään asiakkaalle meneviä dioja.

Tämä skill on Ratialle räätälöity versio Brancoyn yleisestä kuukausiraporttipromptista (`references/yleinen-prompt-v2.md`). Jos jokin asia ei selviä tästä tiedostosta tai viitteistä, noudata yleistä promptia. Ratian omat ratkaisut menevät sen edelle: ei puhujan muistiinpanoja, 14 diaa ja alla olevat määritelmät.

## Asiakas lyhyesti

- **Ratia** on suomalainen vaate- ja kodintekstiilibrändi (tunikat, pyjamat, kylpytakit, raidat). Myyntikanavat: verkkokauppa (Online Store), tukkukauppa SparkLayer Wholesale (tagi `b2b`), omat myymälät ja pop up -myymälät (0 €:n siirrot b2b-tilauksina) sekä pienet muut kanavat (Shop, Draft, Selleasy).
- **Brancoyn rooli:** Meta, Google Ads, Klaviyo ja raportointi. Toimenpiteet ovat siis Brancoyn omia, ja jokaisella kanavadialla (Meta, Google, sähköposti) on "Tärkein toimenpide" absoluuttisella tavoitteella.
- **Tavoite** seurataan Online Store -myynnillä euroina. Vuoden 2026 kuukausitavoitteet ovat yhteensä 438 000 €.
- **Sesonki:** marras–joulukuu on huippu (Finn Fashion Friday, Black Friday, joulu). Tammikuussa palautukset nousevat. Älä anna Brancoylle kunniaa kausivaihtelusta. Vertaa aina samaan kuukauteen vuotta aiemmin.

## Ennen kuin aloitat

1. Lue `references/historia.md`: edellisten kuukausien rivit, tavoitteet, Meta-, Google- ja Klaviyo-historia, varaston lähtötaso ja **avoimet asiat**.
2. Lue `references/maaritelmat-ja-haut.md`: connectorit, väärät connectorit, määritelmät, tarkat haut, kaavat, excelin rakenne ja kalibrointiarvot. Käytä hakuja sellaisinaan.
3. Tarkista lähteet ensin (maaritelmat luku 1): Shopify-domain, Klaviyo-tili, Meta-tilin `is_ads_mcp_enabled` ja ClickContextin plan.
4. Kysy kerralla heti alussa kaikki, mitä ei ole annettu:
   - **Meta-CSV:t**, jos connector ei toimi: kampanjataso, mainosjoukkotaso (Date created) ja mainosjoukot päivittäin raporttikuulta. Mukaan ID:t, CPC (link), CTR (link) ja ostoskoriin lisäykset.
   - **Google Ads Campaign report -CSV** raporttikuulta. Jos kampanjoihin tai konversiotoimintoihin on tullut muutoksia, myös Goals → Summary.
   - **Kuva kasvuexcelistä** (Analytiikkaluvut-välilehden viimeiset rivit), jos excel on muuttunut tai korjauksia on tehty.
   - **Taustaa kuukaudesta:** kampanjat, alet, lanseeraukset, varasto, sivusto- ja mittausmuutokset. Tarkista lanseeraukset ja Meta-muutokset ensin ClickUpista (vain luku) ja kysy vain se, mitä sieltä ei löydy.

   Jos tekijä on jo antanut nämä, älä kysy uudelleen. Jatka muuta työtä (Shopify, Klaviyo, ClickContext) CSV:itä odottaessasi.

## Säännöt koko työhön

1. **Oikea kauppa ja connector ennen jokaista hakua.**
   - Aja `{ shop { name myshopifyDomain } }` yksinään ennen jokaista Shopify-datahakua. Domainin on oltava `ratia-fi.myshopify.com`.
   - Älä koskaan kutsu `switch-shop`-työkalua itse. Jos domain on väärä, pysähdy ja pyydä tekijää vaihtamaan kauppa.
   - Klaviyossa vain `Klaviyo_-_Ratia` (tili ShZM5W). ClickContextissa vain `ClickContext_Ratia`. Meta-tili RATIA Brand.
   - Väärien connectorien lista on määritelmätiedostossa. Jos tarkistus epäonnistuu, älä käytä dataa. Pysähdy ja kerro.
2. **Älä keksi lukuja.** Merkitse lasketut luvut. Merkitse päätelmät sanalla "Oletus:". Mainitse aina jakso ja lähde.
3. **Samat määritelmät kuin aiempina kuukausina** (B2B = tagi b2b, verkkokauppa = Online Store, ihmisistunnot, MER = verkkokauppa ÷ Meta + Google). Kalibroi ensin edellinen kuukausi `historia.md`:n lukuja vasten. Jos jokin sarake poikkeaa yli 0,5 %, pysähdy ja kysy.
4. **Vertailu:** edellinen kuukausi ja sama kuukausi vuotta aiemmin. Jos vuoden takainen vertailu puuttuu, jätä se pois dioista ja kerro tekijälle.
5. **Rehellinen tulkinta.** Sano ääneen, kun otos on pieni. Korrelaatio ei ole kausaliteetti. Alustojen raportoima myynti on yläraja. Klaviyon kampanjoissa on mukana b2b-tilauksia, joten raportoi sähköposti myös ilman niitä.
6. **Ei muutoksia ulkoisiin järjestelmiin** (Shopify, Klaviyo, mainostilit, ClickUp, Google Sheets) ilman nimenomaista lupaa. Tämä työ lukee dataa ja julkaisee uuden yksityisen artefaktin. Kasvuexceliin annetaan liitettävät rivit, taulukkoon ei kirjoiteta.
7. **Asiakkaalle menevä ja sisäinen erikseen.** Datavirheet, korjaukset ja epävarmuudet kerrotaan tekijälle chatissa, ei dioissa. Pakassa ei ole puhujan muistiinpanoja.
8. **Kieli:** luontevaa suomea. Verkkokauppasanastoa saa käyttää ("konversio", "konvertoi", "ostoskorin konversio"), mutta käännöskömpelyyttä ei. Tarkat tuote-, kampanja-, mainosjoukko- ja flow-nimet. Vain raporttikuun kampanjat.

## Vaihe 1: data, kasvuexcel ja kommentit

**1.1 Kalibrointi.** Hae edellinen kuukausi kuukausirivin hauilla ja vertaa `historia.md`:hen. Täsmäävä tulos osoittaa, että haut ja kauppa ovat oikeat.

**1.2 Raporttikuukauden data** (maaritelmat luvut 3–7):
- **Shopify:** kuukausirivin haut 13 kk:lta, kate kanavittain, päivittäinen myynti, tuotteet, alennuskoodit, liikenteen lähteet, laitteet, uudet ja palaavat, 0 €:n b2b-tilaukset sekä varasto ja hankintahinnat.
- **Meta:** kampanja- ja mainosjoukkotaso (connector tai CSV).
- **Google:** CSV:n "Total: Account" -rivi ja kampanjarivit.
- **Klaviyo:** flow- ja kampanjaraportit raporttikuulle sekä b2b-tarkistus tilaustasolla.
- **ClickContext:** CRO-yleiskuva, funneli lähteittäin ja ostoskorit (jos Free-plan sallii).

**1.3 Analyysit** (`references/analyysit.md`): 0 €:n siirrot, seisova varasto, loppuneet tuotteet, täydennystarve, palautukset, ostoskorit ja hankintahintojen laatu. Ne ovat raskaita, joten aja ne taustalla (Agent) samalla kun teet kuukausirivin.

**1.4 Kasvuexcel.** Anna liitettävät rivit sarkaineroteltuina (maaritelmat luku 9):
- **VERKKOKAUPPA** sarakkeet C–K: kävijät, istunnot, konversio, tilaukset, KA (B2C), palaavat (B2C), online, B2B, kassa ja muut
- **META:** CPC, CTR, klikit, kulu, conv value
- **GOOGLE:** kulu, konversiot, conv value
- Lisäksi tarkistusluvut kaavasarakkeille: Total, markkinointi, SBM, ROAS ja MER.

**1.5 Tavoitetaulukko.** Anna kuukauden toteuma (Online Store) ja tarkista summat: kertymä tammikuusta raporttikuuhun, ero tavoitteeseen, kertymä % ja koko vuoden ennuste. Ilmoita excelin kaavavirheet (tunnetut virheet on listattu määritelmätiedostossa).

**1.6 Kommentit (asiakkaalle, copy-paste).** Jokainen osio alkaa lihavoidulla otsikkorivillä (pääluvut ja muutos lokakuusta / vuoden takaa). Sen jälkeen 4–8 lyhyttä bullettia, joissa on luku, muutos ja selittävä tekijä.
- **Kauppa:** myynti, tilaukset, konversio, KA, palaavat, kanavat, kampanjapiikit päivittäin (esim. FFF), myydyimmät tuotteet, mikä selittää kehityksen (sesonki vuoden takaiseen verrattuna).
- **Meta:** kulu, ROAS, ostot, CPA, CPM, CPC ja klikistä ostoon. Yksi bullet jokaisesta mainosjoukosta, jolla oli kulua. Tärkein toimenpide Brancoyn Meta-prosessin mukaan.
- **Google Ads:** kulu, arvo, ROAS, konversiot, CPA ja kampanjat. Tärkein toimenpide.
- **Sähköposti (Klaviyon attribuoima):** yhteensä ja ilman b2b-tilauksia, flowt ja kampanjat. Tärkein toimenpide.
- **Mainonta yhteensä:** kulut, MER, kate mainoskulujen jälkeen, alustojen osuus ja rajatuotto (Oletus).
- **Varasto ja ostoskorit:** 3–5 bullettia ja Tärkein toimenpide.

**1.7 Pysähdy** ja näytä tekijälle:
- kasvuexcelin rivit
- tavoitteen toteuma ja summat
- kommentit
- analyysien tulokset
- **Sinulle (ei asiakkaalle):** datavirheet ja korjaukset, mittaushavainnot, oletukset, puuttuvat tiedot ja ehdotetut kysymykset Ratialle

Jatka Vaiheeseen 2 vasta hyväksynnän jälkeen.

## Vaihe 2: pakka

Lue `references/deck.md` ja toimi sen mukaan. Lyhyesti:

1. Kopioi `assets/deck_template/` työkansioon (scratchpad) ja `assets/data_2026-11.json` sinne nimellä `data.json`.
2. Päivitä `data.json` (13 kk liukuvasti, tekstit) ja aja `scripts/gen_charts.py`. Se tuottaa vuosi-, tavoite- ja liitedian.
3. Päivitä muiden diojen luvut, otsikot ja tekstit HTML:nä uuden kuukauden datasta.
   - Otsikko on johtopäätöslause, kaksisävyinen.
   - Jokaisessa datadiassa on lähderivi jaksoineen.
   - Kanavadioilla on "Tärkein toimenpide": Brancoyn oma teko, aikaraja ja absoluuttinen tavoite.
   - Sitova välilyönti luvun ja yksikön väliin sekä tuhaterottimeksi.
4. Hae lisäarvoa, jota excel ei näytä, ja merkitse päätelmät oletuksiksi. Esimerkkejä:
   - mikä kanava, kampanja, tuote tai flow selittää kokonaismuutoksen
   - kate mainoskulujen jälkeen ja nollatulos-MER
   - alustojen osuus verkkomyynnistä ja rajatuotto
   - kampanjapiikin osuus kuusta
   - mihin kuukausiin tavoite-ero keskittyy
5. **Seuranta:** tarkista `historia.md`:n avoimet asiat. Toteutuivatko edellisen kuun Tärkeimmät toimenpiteet ja niiden tavoitteet? Kerro tulos neutraalisti kanavadialla.
6. Tarkista ulkoasu **oikeilla fonteilla** (deck.md luku 6) ja korjaa ylivuodot. Julkaise **uutena artefaktina**. Älä koskaan muokkaa aiempien kuukausien pakkoja.

## Lopuksi

**Päivitä `references/historia.md`:**
- uusi kuukausirivi ja tarkat luvut
- tavoitteen toteuma
- Meta-, Google- ja Klaviyo-luvut
- varaston ja palautusten tilanne
- uudet Tärkeimmät toimenpiteet tavoitteineen avoimiin asioihin, ja toteutuneet pois
- pakan linkki, slug ja versio

Jos skill on repossa (`.claude/skills/`), muokkaa tiedostoa siellä ja ehdota committia. Jos skill on asennettu profiiliin, anna päivitetty `historia.md` tekijälle tiedostona ja muistuta päivittämään skill.

**Loppuviesti tekijälle (suomeksi, tiivis):**
1. Pakan linkki.
2. Kasvuexcelin liitettävät rivit, jos niitä ei ole jo annettu.
3. Sisäinen lista:
   - tehdyt korjaukset
   - oletukset
   - puuttuvat tiedot
   - asiat, jotka kannattaa tarkistaa ennen palaveria (esim. pienet otokset, b2b-tilaukset sähköpostissa, ClickContextin rajoitukset, avoimet kysymykset Ratialle)
4. Muistutus: artefakti on yksityinen, kunnes se jaetaan Share-valikosta.

## Tiedostot

- `references/historia.md`: raportoidut luvut 4/2025 alkaen, tavoitteet, Meta-, Google- ja Klaviyo-historia, varaston lähtötaso, avoimet asiat ja pakkojen linkit.
- `references/maaritelmat-ja-haut.md`: connectorit, väärät connectorit, määritelmät, ShopifyQL-haut, Meta-, Google-, Klaviyo- ja ClickContext-ohjeet, kaavat, kasvuexcelin rakenne ja kalibrointiarvot.
- `references/analyysit.md`: varasto-, täydennys-, palautus-, ostoskori- ja 0 €:n siirtoanalyysien menetelmät.
- `references/deck.md`: 14 diaa ja niiden sisältö, tekstisäännöt, ilme ja CSS-luokat, ylivuodot, tarkistus oikeilla fonteilla, julkaisu ja vuodenvaihde.
- `references/yleinen-prompt-v2.md`: Brancoyn yleinen kuukausiraporttiprompti, johon tämä skill perustuu.
- `assets/deck_template/`: marraskuun 2026 lopullinen pakka pohjaksi (`deck.json`, `deck.css`, `slides/*.html`).
- `assets/data_2026-11.json`: vuosi-, tavoite- ja liitedian data marraskuulta 2026, malliksi seuraavalle kuulle.
- `scripts/gen_charts.py`: generoi `year.html`-, `target.html`- ja `appendix.html`-diat `data.json`:sta.
- `scripts/tr2csv.py`: muuntaa ShopifyQL-tuloksen CSV:ksi ja tarkistaa samalla kaupan domainin.
