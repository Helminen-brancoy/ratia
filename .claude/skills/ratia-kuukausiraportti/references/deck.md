# Ratia-pakka: rakenne, ilme ja julkaisu

Pakkapohja on `assets/deck_template/`: marraskuun 2026 lopullinen pakka sellaisenaan (`deck.json`, `deck.css` ja `slides/*.html`, 14 diaa). Rakenne ja ulkoasu ovat siis valmiit. Joka kuukausi päivitetään luvut, otsikot ja tekstit. Vuosi-, tavoite- ja liitedia generoidaan skriptillä `scripts/gen_charts.py`, muut diat muokataan käsin HTML:nä.

## Sisällys
1. Työnkulku
2. Diat ja niiden sisältö
3. Tekstisäännöt
4. Ilme ja CSS-luokat
5. Tilabudjetti ja ylivuodot
6. Tarkistus oikeilla fonteilla
7. Julkaisu artefaktiksi
8. Vuodenvaihde

---

## 1. Työnkulku

```bash
SK=<skillin kansio>
W=<scratchpad>/<kk>/deck        # esim. .../scratchpad/dec/deck
mkdir -p $W && cp -r $SK/assets/deck_template $W/project
cp $SK/assets/data_2026-11.json $W/data.json
# 1) päivitä data.json: liu'uta 13 kk (poista vanhin, lisää raporttikuu), päivitä tekstit
python3 $SK/scripts/gen_charts.py $W/data.json $W/project/slides
# 2) muokkaa muut diat käsin (luku 2), 3) päivitä deck.json (luku 7)
```

- Kopioi pohja aina työkansioon. Älä muokkaa skillin omaa kopiota.
- `gen_charts.py` laskee summat, MER:t ja palkkien korkeudet ja tulostaa tavoitteen kertymän tarkistettavaksi. Se ei keksi lukuja: kaikki arvot tulevat `data.json`:sta. Tavoitedian KPI-tekstit kirjoitetaan `data.json`:iin käsin tulosteen perusteella.
- `assets/data_2026-11.json` tuottaa marraskuun diat tavu tavulta samoina. Sillä voi testata, että generaattori toimii.
- Sivunumerot ovat footerissa (`<p class="fp">NN</p>`) ja osionumerot metarivillä (`<p class="mn">NN</p>`). Jos lisäät tai poistat dian, päivitä molemmat sekä `deck.json`:n `order` ja `sections`.

## 2. Diat ja niiden sisältö

| Sivu | id | Osio (meta) | Sisältö | Data |
|---|---|---|---|---|
| – | cover | – | Tumma kansi: "Ratia × Brancoy", "Kasvupalveluiden kuukausiraportti", iso kuukausiotsikko. Alarivillä aiheet (ei työkaluja). | kuukausi |
| 02 | summary | 01 Yhteenveto | Pääviesti otsikkona, nostot (lead), 4 isoa lukua vertailuineen | rivi + vertailut |
| 03 | ads | 02 Mainonta yhteensä | Taulukko edellinen kk / raporttikuu: mainoskulut, alustojen myynti, ROAS, verkkokauppa, MER, kate mainoskulujen jälkeen. Kortti "Mitä tämä tarkoittaa". | Shopify + Meta + Google |
| 04 | meta | 02 Meta | Kampanja- ja mainosjoukkotaulukko (kulu, ostot, CPA, ROAS, CTR), **Tärkein toimenpide** -laatikko | Meta-CSV:t |
| 05 | google | 02 Google Ads | 3–4 lukua, kampanjataulukko (PMAX, haku), **Tärkein toimenpide** | Google-CSV |
| 06 | traffic | 03 Liikenne ja konversio | Luvut: kävijät, istunnot, konversio, ostoon päättyneet. Taulukko liikenteen lähteistä tai laitteista ja kortti tulkinnasta. | sessions-haut |
| 07 | sales | 03 Myynti | Luvut ja taulukko: kampanjapiikit (esim. FFF), myydyimmät tuotteet, uudet ja palaavat | sales-haut |
| 08 | email | 03 Sähköposti | 3 lukua (yhteensä, flowt, kampanjat), flow- ja kampanjataulukko, **Tärkein toimenpide** | Klaviyo |
| 09 | year | 04 Vuosi kuvaajana | Pinotut palkit (verkkokauppa + B2B) 13 kk, mainoskulut omana rivinään, MER-rivi | `gen_charts.py` |
| 10 | target | 04 Tavoite <vuosi> | Tavoite (katkoviiva) vs. toteuma kuukausittain, 3 lukua: kertymä %, mistä ero syntyi, ennuste | `gen_charts.py` |
| 11 | stock | 05 Varasto | Loppuneet ja täydennettävät tuotteet, seisova varasto euroina | `analyysit.md` |
| 12 | baskets | 05 Ostoskorit | Yhden tuotteen tilausten osuus, ostoskorin konversio korikoon mukaan (vaakapalkit), parit | `analyysit.md` |
| 13 | discuss | 06 Keskusteltavaa | Tumma dia, 2–3 kysymystä Ratialle | avoimet asiat |
| 14 | appendix | 07 Liite | Kuukausitaulukko 13 kk, raporttikuu korostettuna, yhteensä-rivi raporttivuodelta | `gen_charts.py` |

**Kanavadiat (meta, google, email)** päättyvät "Tärkein toimenpide" -laatikkoon (`.act` > `.al` + `.at`). Brancoy hoitaa Metan, Googlen ja Klaviyon, joten toimenpide on Brancoyn oma. Siinä on konkreettinen teko, aikaraja ja absoluuttinen tavoite (kpl tai €). Esimerkki: "Uutuudet-konseptista 1–6 jatkoversiota uudeksi packiksi (Uutuudet - Pack 2), vain varastossa olevista tuotteista. Tavoite joulukuulle 120 ostoa, CPA enintään 9 €." Seuraavassa raportissa kerrotaan, toteutuiko se.

## 3. Tekstisäännöt

- **Luontevaa suomea.** Verkkokauppasanastoa saa käyttää, mutta käännöskömpelyyttä ei. Sallittuja ovat "konversio", "konvertoi", "ostoskorin konversio", "pack" ja "CPA". Älä käytä ilmauksia "korin valmistuminen" tai "iteraatio" (käytä "jatkoversio"). Kirjoita "b2b-tagilla merkityt", ei "b2b-tagatut".
- **Otsikko on johtopäätöslause**, ei aihe. Kaksisävyinen muoto: `<h2 class="h">Pääväite, <span class="g">harmaa jatko.</span></h2>`. Yksirivinen otsikko ilman harmaata osaa on myös sallittu.
- **Muutokset:** "+67 % lokakuusta (5,3 → 8,9 k€)" tai "Lokakuussa 5,3 k€". Lyhennettä "vs." käytetään vain lähderiveillä.
- **Alustojen luvut:** "Google raportoi 44,7 k€ myyntiä", ei "Google tuotti".
- **Kansi kertoo aiheet**, ei työkaluja.
- Jokaisessa datadiassa on lähderivi (`<p class="src">`): lähde, tarkka jakso ja tarvittaessa lyhyt määritelmä.
- **Sitova välilyönti** (U+00A0) luvun ja yksikön väliin (%, €, k€, kpl, kk) ja tuhaterottimeksi: `143 194 €`, `2,79 %`. Tuotenimen ja taivutuspäätteen väliin nbsp + U+2011 (sitova tavuviiva): "Punainen ‑tunikan". Inline-tyylitetyt spanit (`white-space:nowrap`) poistuvat tyypin puhdistuksessa, joten älä käytä niitä.
- **Miinusmerkki** on U+2212 (−).
- **Ei puhujan muistiinpanoja** (`<aside>`). Datavirheet ja epävarmuudet kerrotaan tekijälle chatissa, ei dioissa.
- Vain raporttikuun kampanjat. Käytä tarkkoja tuote-, kampanja-, mainosjoukko- ja flow-nimiä.
- Älä anna Brancoylle kunniaa muutoksista, jotka sesonki tai kampanjat (FFF, Black Friday, joulu) selittävät. Vertaa samaan kuukauteen vuotta aiemmin.
- Älä toista edellisen kuukauden tekstejä sellaisenaan.

## 4. Ilme ja CSS-luokat

Brancoy Design System (https://claude.ai/artifact/HKUa7QBtWXzMvwqcf8aqjS, slug `842698fa-682a-4721-b933-30e9cc405375`, namespace `brancoydesignsystem_f69b7d`, versio 1796239056-d225).

- **Kangas** 1920×1080. Padding 176 / 128 / 160, `section.tight` 152 / 128 / 140 ja gap 20. Metarivi ylhäällä ja footer alhaalla absoluuttisesti.
- **Taustat:** sisältödiat valkoiset, kansi ja keskusteltavaa tummat (`section.dark`), korostukset hiekka (#f2eeea).
- **Typografia:** otsikot ja isot luvut Inter Display, leipäteksti InterVariable, metarivit ja numerot Geist Mono.
- **Logot:** `brancoy-lockup-black.png` vaalealla ja `-sand.png` tummalla pohjalla, polku `project/ds/brancoydesignsystem_f69b7d/assets/logo/`.

Keskeiset luokat (`deck.css`):

| Luokka | Käyttö |
|---|---|
| `.meta` (`.mn` `.ms` `.mc`) | Metarivi: osionumero, osion nimi, "Ratia · jakso" |
| `.h`, `.g` | Otsikko ja sen harmaa jatko |
| `.lead` | Nostoteksti (summary) |
| `.kpis`, `.kpis.k3`, `.kpi` (`.kl` `.kv` `.kd`) | 4 tai 3 isoa lukua: otsikko, arvo, selite |
| `.tbl`, `.mtbl`, `.ctbl` | Taulukko, tiivis taulukko ja kompakti taulukko. Rivit `tr.hl` (korostus), `tr.tot` (yhteensä), `tr.muted`. |
| `.card` (`.ch` `.ct` `.cb` `.cn`), `.scard` | Kortti ja varastokortti |
| `.act` (`.al` `.at`) | Tärkein toimenpide |
| `.row`, `.stack`, `.cols3`, `.spacer` | Asettelu |
| `.leg`, `.lk1–3`, `.lkt`, `.ln` | Kuvaajan selite ja huomio |
| `.ygrid`, `.ycol`, `.yb1–3`, `.yv`, `.ym`, `.ymer` | Vuosidian kuvaaja |
| `.tgrid`, `.tcol`, `.tpair`, `.tt`, `.ta` | Tavoitedian kuvaaja |
| `.hb`, `.hbl`, `.hbb`, `.hbv` | Vaakapalkit (baskets). `.hbv` on nowrap, jotta "47 %" ei rivity. |
| `.q`, `.qn`, `.qt` | Kysymykset (discuss) |
| `.src`, `.foot` | Lähderivi ja footer |

**Tyypin rajoitukset:** inline-tyylitetyt spanit poistuvat, eikä taulukon soluihin upotettu div-palkki (`.sbar`) renderöidy. Älä käytä niitä. Palkit tehdään omina diveinään (vaakapalkit `.hb`) tai kuvaajagridissä.

## 5. Tilabudjetti ja ylivuodot

- Sisällön on mahduttava footerin yläpuolelle. Tiheissä dioissa käytä `class="tight"`.
- Yhden rivin otsikoksi tarkoitettu otsikko ei saa rivittyä. Lyhennä sitä tarvittaessa.
- Jos dia vuotaa yli, korjaa järjestyksessä:
  1. lyhennä tekstiä
  2. siirrä selitys lähderiville
  3. lyhennä lähderiviä
  4. vaihda taulukko `.ctbl`-luokkaan tai kortti `.scard`-luokkaan
  5. poista toissijainen rivi tai kortti
- Marraskuussa 2026 ylivuotoja oli traffic-, email-, meta-, appendix- ja stock-dioissa. Ne korjattiin tight-luokalla, yksirivisillä otsikoilla, lyhyemmillä lähderiveillä sekä `.ctbl`- ja `.scard`-luokilla.

## 6. Tarkistus oikeilla fonteilla

Emulaattorin varafontti on kapeampi kuin Inter, joten se **piilottaa ylivuodot**. Tarkista pakka `anthropic-skills:artifact-emulator`-skillillä aina ennen kuin annat linkin tekijälle, ja käytä oikeita fontteja:

1. Kopioi väliaikaisesti työkansioon:
   - `/usr/share/fonts/opentype/inter/InterDisplay-Regular.otf` → `project/ds/brancoydesignsystem_f69b7d/assets/fonts/InterDisplay-Regular.woff2`
   - `/usr/share/fonts/opentype/inter/Inter-Regular.otf` → `…/InterVariable.woff2`
2. Avaa pakka emulaattorissa. **Klikkaa diaa ensin**, ja suurenna viewport (2400×1600) vasta sen jälkeen. Jos viewport suurennetaan ensin, diaklikkaus ei toimi.
3. Kuvakaappaa jokainen dia (clip {x:38, y:132, width:2324, height:1306}) ja tarkista, ettei mikään mene päällekkäin, vuoda footerin päälle tai rivity oudosti.
4. **Poista väliaikaiset fonttikopiot** ennen julkaisua. Julkaistavat fontit tulevat design systemistä `copy_file`-kutsuilla.

## 7. Julkaisu artefaktiksi

**Joka kuukausi tehdään uusi artefakti.** Aiempiin pakkoihin ei kosketa (lista tiedostossa `historia.md`).

1. `mcp__claude-artifacts__guide` intent `slides` (kerran istunnossa).
2. `create_from_type`: slug `3e9dc3d6-8a10-4143-ac0b-5af4f2b03a61` (Slides-tyyppi, Deck v5), title `Ratia – kuukausiraportti <kuukausi> <vuosi>`. Tallenna palautuva slug ja version.
3. Lue tyypin ohje kerran (`read_file` path `SKILL.md` uudesta artefaktista). Tyypin omiin tiedostoihin ei kosketa.
4. Kopioi design systemin tiedostot kahdella `copy_file`-kutsulla. Jokainen kutsu käyttää `base_version`-arvona edellisen kutsun palauttamaa versiota.
   - Kutsu A (fontit): `from_slug` 842698fa-682a-4721-b933-30e9cc405375, `project/assets/fonts/InterDisplay-Regular.woff2` ja `project/assets/fonts/InterVariable.woff2` → `project/ds/brancoydesignsystem_f69b7d/assets/fonts/…`
   - Kutsu B (logot): `project/assets/logo/brancoy-lockup-black.png` ja `brancoy-lockup-sand.png` → `project/ds/brancoydesignsystem_f69b7d/assets/logo/…`
5. Päivitä `deck.json`:
   - `title`
   - `sections`-kuvaukset (kuukausi)
   - `createdOnFiles.at` ja `designSystems[0].copiedAt` nykyhetkeen
   - `designSystems[0].version`, jos design systemiä on päivitetty
6. Tarkista ulkoasu oikeilla fonteilla (luku 6).
7. Kutsu `list_files`, ja sitten `publish_files`: `slug`, `base_version` = viimeisin versio, `mode` `patch`, `label` esim. "Joulukuu 2026 – ensimmäinen versio". Tiedostot:
   - `project/deck.json`
   - `project/deck.css`
   - `project/slides/<id>.html` kaikille 14 dialle
   - `path` = absoluuttinen polku työkansiossa
8. Korjauskierroksilla tee ensin `list_files` ja käytä sen versiota. Lähetä vain muuttuneet tiedostot. Jos väliin on tullut versio, jota et itse julkaissut, kerro siitä tekijälle ennen julkaisua: editorissa tehdyt muutokset voivat jäädä alle.

Artefakti on yksityinen, kunnes tekijä jakaa sen Share-valikosta. Muistuta tästä loppuviestissä.

## 8. Vuodenvaihde

- **Joulukuun raportti (tehdään tammikuussa 2027):** tavoitedia kattaa koko vuoden (`report_month_index` 11). Ennusteen tilalle tulee koko vuoden toteuma ja vertailu tavoitteeseen 438 k€. Huomaa excelin otsikon 500 000 € -virhe.
- **Tammikuun 2027 raportista alkaen:** vuosidia ja liite ovat liukuvat 13 kuukautta, joten `data.json`:sta poistetaan vanhin kuukausi ja lisätään uusin. Tavoitedia vaatii vuoden 2027 kuukausitavoitteet. Kysy ne tekijältä ja tallenna `historia.md`:hen. Liitteen yhteensä-rivi on raporttivuodelta (`ytd_months`, `ytd_label`, esim. 1 ja "1/2027").
