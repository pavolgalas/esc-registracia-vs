"""Texty návodu. Úpravy obsahu robte tu – logika appky je v app.py."""

AKTUALIZOVANE = "4. 12. 2026"

UVOD = (
    "V nadväznosti na smernicu Ministerstva školstva, výskumu, vývoja a mládeže SR č. 48/2026 "
    "o použití, štruktúre údajov a technickom vyhotovení preukazu študenta majú slovenské vysoké školy "
    "od 1. 9. 2027 vydávať preukazy študenta s povinnými prvkami európskeho študentského preukazu "
    "(European Student Card, ESC), a to pre študentov vo všetkých formách a stupňoch štúdia. "
    "Prvým predpokladom vydávania ESC je registrácia vysokej školy do ESC Routra, "
    "platformy Európskej komisie na vydávanie a overovanie ESC."
)

V_SKRATKE = """
- Registruje sa **vysoká škola sama**, aj keď bude ESC za ňu vydávať dodávateľ preukazov.
- Registráciu robí **oprávnený zástupca** – zamestnanec, ktorého škola poverí konať v jej mene. Nemusí to byť štatutár.
- Potrebujete **PIC kód** školy a osobný účet **EU Login** alebo **MyAcademicID**. Pôvodný účet, ktorým bola škola zaregistrovaná v systémoch Európskej komisie, nie je potrebný.
- Registráciu overuje helpdesk ESC. Ďalších používateľov a dodávateľa pridáte až po aktivácii účtu.
"""

# Oficiálny videonávod EK. Variant youtube-nocookie.com nenastavuje súbory cookies pred spustením videa.
VIDEO_URL = "https://www.youtube-nocookie.com/embed/l7iecGtKQQc?rel=0&hl=sk&cc_load_policy=1&cc_lang_pref=sk"
VIDEO_ODKAZ = "https://youtu.be/l7iecGtKQQc"
VIDEO_POPIS = (
    "Oficiálny videonávod Európskej komisie k registrácii a práci v ESC Routri (v angličtine). "
    "Titulky v iných jazykoch vrátane slovenčiny sú strojovo generované, pojmy v nich preto nemusia byť presné. "
    "Aktuálne rozhranie ESC Routra sa môže od videa mierne líšiť."
)

# ---------- Čo je ESC (zdroje: portál Erasmus+ – stránky About, How it works, Benefits; všeobecné špecifikácie ESC 12/2025) ----------
# Odkazy: všeobecné o ESC → O_ESC_ZDROJE (karta Čo je ESC); registrácia a vydávanie → ODKAZY (karta Dokumenty a webinár).

O_ESC_UVOD = """
**ESC nie je nový študentský preukaz.** Tvoria ho technické a vizuálne prvky, ktoré vysoké školy pridávajú
na svoje existujúce preukazy študenta, fyzické aj digitálne. Vďaka nim možno v celej Európe jednoducho overiť
status študenta, teda to, že je aktuálne zapísaný na vysokej škole.

Preukazy s prvkami ESC sa vydávajú a overujú cez **ESC Router**, digitálnu platformu Európskej komisie,
ktorá umožňuje overovať status študenta v reálnom čase.
"""

O_ESC_SLOVENSKO = (
    "Slovenské vysoké školy majú podľa smernice MŠVVaM SR č. 48/2026 vydávať preukazy študenta "
    "s povinnými prvkami ESC od 1. 9. 2027. Postup registrácie školy do ESC Routra nájdete na karte s postupom registrácie."
)

O_ESC_PRVKY = """
- **Logo ESC** – QR kód, text „European Student Card“ a vlajka EÚ. Spolu potvrdzujú pravosť a platnosť preukazu
  na európskej úrovni. Logo môže byť vodorovné alebo zvislé, pravidlá jeho použitia určuje grafický manuál.
- **Číslo ESCN** (European Student Card Number) – jedinečné číslo karty, podľa ktorého sa preukaz identifikuje a overuje.
- **Identifikátor ESI** (European Student Identifier) – umožňuje študentovi na mobilite jednoznačne sa preukázať
  ako študent pri online prístupe k študentským službám. Na preukaz sa netlačí.

Po naskenovaní QR kódu bežným smartfónom sa zobrazí stránka ESC Routra s informáciou, či je karta platná.
Zobrazí sa pritom len číslo karty (ESCN). ESC Router uchováva len minimálne nevyhnutné údaje.
"""

O_ESC_PRINOSY = [
    ("Študentom", [
        "v zahraničí sa preukážu ako študenti svojím súčasným preukazom",
        "ľahší prístup k študentským službám na hostiteľskej škole aj mimo nej",
        "status „európskeho študenta“",
    ]),
    ("Vysokým školám", [
        "širšie uznávanie preukazov ich študentov v Európe",
        "ľahší prístup ich študentov na mobilite k službám a výhodám v zahraničí",
        "bezpečné overenie statusu prichádzajúcich študentov s ESC",
    ]),
    ("Poskytovateľom služieb", [
        "overenie statusu študenta v reálnom čase",
        "väčšia istota vďaka spoločnej európskej študentskej identite",
        "širší okruh používateľov – študentov na mobilite",
    ]),
]

O_ESC_POVOD = (
    "ESC vznikol v roku 2016 ako projekt financovaný EÚ, ktorého cieľom bolo uľahčiť študentom prístup k službám "
    "v celej Európe bez toho, aby im počas mobility musel byť vydaný nový študentský preukaz. Dnes je ESC jednou "
    "zo súčastí iniciatívy European Student Card Initiative (ESCI) programu Erasmus+, ku ktorej patria aj "
    "Erasmus Without Paper (EWP) a aplikácia Erasmus+."
)

# Oficiálne video EK zo stránky Erasmus+ „Communication materials“ (audiovizuálny portál EK, ref. I-257725).
VIDEO_ESC_URL = "https://audiovisual.ec.europa.eu/corporateplayer/index.html?ref=I-257725&lg=EN&sublg=none&autoplay=false"
VIDEO_ESC_ODKAZ = "https://audiovisual.ec.europa.eu/en/media/video/I-257725"
VIDEO_ESC_POPIS = "Benefits of the European Student Card – oficiálne video Európskej komisie s úvodom do ESC."

O_ESC_ZDROJE = [
    ("Video: Benefits of the European Student Card", "https://audiovisual.ec.europa.eu/en/media/video/I-257725", "Oficiálne video Európskej komisie s úvodom do ESC, na audiovizuálnom portáli Komisie."),
    ("Stránka o ESC na portáli Erasmus+", "https://erasmus-plus.ec.europa.eu/european-student-card-initiative/card", "Všeobecné informácie a novinky (v angličtine)."),
    ("O európskom študentskom preukaze", "https://erasmus-plus.ec.europa.eu/european-student-card-initiative/card/about", "Ciele a vývoj ESC (v angličtine)."),
    ("Ako ESC funguje", "https://erasmus-plus.ec.europa.eu/european-student-card-initiative/card/how-it-works", "ESC Router, ESCN, ESI a logo ESC (v angličtine)."),
    ("Prínosy ESC", "https://erasmus-plus.ec.europa.eu/european-student-card-initiative/card/benefits", "Pre študentov, vysoké školy a poskytovateľov služieb (v angličtine)."),
]
O_ESC_ZDROJE_POZNAMKA = "Dokumenty k registrácii a vydávaniu ESC (smernica, špecifikácie, grafický manuál, helpdesk) nájdete na karte Dokumenty a webinár."
ODKAZY_POZNAMKA = "Dokumenty k registrácii a vydávaniu ESC. Všeobecné informácie o ESC nájdete na karte Čo je ESC."

FORMULAR_UVOD = (
    "Pri každom kroku nájdete stručný postup a v časti Podrobnosti viac informácií. "
    "Keď máte krok hotový, odškrtnite ho a na konci kliknite na **Uložiť stav**. "
    "Ďalší krok, ktorý vás čaká, je rozbalený."
)

# id kroku = názov stĺpca v hárku `stav`
KROKY = [
    {
        "id": "k1",
        "nazov": "Určte oprávneného zástupcu",
        "text": "Určte zamestnanca, ktorý bude v oblasti ESC konať v mene školy a prijme za ňu právne dokumenty k ESC Routru.",
        "detail": """
**Nemusí to byť štatutár.** Môže to byť ktorýkoľvek zamestnanec, ktorého škola podľa svojich pravidiel
poverí konať v tejto oblasti v jej mene, napr. prorektor, kvestor, vedúci zahraničného oddelenia alebo CIT.
Podmienky ESC hovoria o „zákonnom alebo oprávnenom zástupcovi“ a spôsob určenia nechávajú na pravidlá každej školy.

Ak poverenie nevyplýva priamo z interných predpisov školy, odporúčame ho mať písomne (stačí e-mailom),
pretože prevádzkovateľ Routra si môže oprávnenie overiť.

Pri prvej registrácii prijíma právne dokumenty len tento jeden používateľ. Ďalších kolegov môže pridať až po aktivácii účtu,
ich počet však nie je obmedzený. Aj oni potom budú mať prístup k profilu školy v ESC Routri.
""",
    },
    {
        "id": "k2",
        "nazov": "Prihláste sa do ESC Routra",
        "text": "Oprávnený zástupca sa prihlási na [router.europeanstudentcard.eu](https://router.europeanstudentcard.eu/) cez EU Login alebo MyAcademicID. Ak nemá ani jeden z týchto účtov, klikne pri EU Login na „Create an account“ a účet si najprv vytvorí.",
        "detail": """
- **Nie je potrebné použiť účet, ktorým bola škola pôvodne registrovaná v systémoch Európskej komisie**
  (EU Funding & Tenders Portal, EWP a pod.). Stačí osobný účet oprávneného zástupcu. Ak ho nemá, vytvorí si ho počas registrácie.
- **EU Login** je prihlasovacia služba Európskej komisie. Účet je viazaný na osobu a jej e-mail, nie na školu.
- **MyAcademicID** umožňuje prihlásiť sa účtom vašej školy, ak je škola zapojená do federácie eduGAIN.
- Použite pracovný e-mail na doméne školy. V registračnom formulári ESC Routra uveďte **ten istý e-mail**,
  aký má účet EU Login alebo MyAcademicID, ktorým sa prihlasujete.
""",
    },
    {
        "id": "k3",
        "nazov": "Vyplňte registračný formulár",
        "text": "Po prihlásení oprávnený zástupca vyplní registračný formulár ESC Routra, ktorým žiada o prístup školy.",
        "detail": """
| Údaj | Čo uviesť |
|---|---|
| Typ organizácie | Vysoká škola (higher education institution) |
| Identifikátor | PIC kód školy |
| Krajina, mesto | Slovensko, sídlo školy |
| Oprávnený zástupca | Meno, priezvisko a e-mail |

PIC (Participant Identification Code) je deväťmiestny kód z portálu EU Funding & Tenders.
Škola ho používa v projektoch Erasmus+, pozná ho vaše zahraničné oddelenie.
Po prihlásení do tejto appky vidíte PIC svojej školy hore pod jej názvom.
""",
    },
    {
        "id": "k4",
        "nazov": "Prijmite právne dokumenty",
        "text": "Oprávnený zástupca si prečíta a v mene školy prijme tri dokumenty. Pri prvej registrácii ich prijíma len tento jeden používateľ.",
        "detail": """
- **Terms & Conditions** – pravidlá používania Routra a vydávania ESC.
- **Privacy Statement** – aké osobné údaje sa v Routri spracúvajú a aké práva majú dotknuté osoby.
- **Joint Controllership Arrangement (JCA)** – rozdelenie zodpovednosti za ochranu údajov medzi Európsku komisiu a školu.

Odporúčame dať dokumenty vopred prečítať zodpovednej osobe za ochranu osobných údajov.
Ak ich škola neprijme do troch mesiacov od registrácie, účet môže zaniknúť.
""",
    },
    {
        "id": "k5",
        "nazov": "Účet školy je aktívny",
        "text": "Helpdesk ESC skontroloval údaje, nastavil škole stav „Active“ a oprávnený zástupca dostal potvrdzujúci e-mail.",
        "detail": """
Helpdesk si môže vyžiadať doplnenie alebo potvrdenie údajov. Sledujte e-mail uvedený vo formulári vrátane priečinka so spamom.
Tento krok odškrtnite až po doručení potvrdenia.
""",
    },
    {
        "id": "k6",
        "nazov": "Pridajte ďalších používateľov",
        "text": "Po aktivácii pridajte v ESC Routri ďalších používateľov, najmä technického administrátora, aby prístup nezávisel od jednej osoby.",
        "detail": """
Len používateľ s rolou technického administrátora môže vygenerovať API token.
Ďalší postup závisí od toho, kto bude za školu vydávať ESC – pozrite si kartu „Po registrácii“.
""",
    },
]

# ---------- predošlá registrácia v ESC Routri ----------

PREVERENIE = {
    "": "Zatiaľ nepreverené",
    "mame_pristup": "Účet sme našli a máme k nemu prístup",
    "bez_pristupu": "Účet existuje, ale nevieme, kto ho spravuje",
    "nenasli": "Interne sme o účte nič nezistili",
}

PREDOSLA_REG_NADPIS = "Vaša škola už pravdepodobne má účet v ESC Routri"

PREDOSLA_REG_TEXT = """
Podľa informácií od tímu ESC Európskej komisie je v ESC Routri zaregistrovaná organizácia
**„{nazov}“**. Registrácia mohla vzniknúť skôr a súčasní kolegovia o nej nemusia vedieť.
Skôr než začnete novú registráciu, preverte, či a kto má k tomuto účtu prístup.
"""

PREDOSLA_REG_DOPLNOK = {
    "umb": (
        "**Pozor:** registrácia je vedená na úrovni **Ekonomickej fakulty**. Overte, či môže slúžiť "
        "celej univerzite, alebo treba riešiť registráciu za UMB ako celok. Túto otázku odporúčame "
        "konzultovať s národnou agentúrou."
    ),
}

PREDOSLA_REG_POSTUP = """
**Ako postupovať**

1. **Preverte interne,** kto mohol školu registrovať: zahraničné oddelenie (Erasmus+), CIT alebo správa
   informačných systémov, pracovisko vydávajúce preukazy študenta (aj ISIC), prípadne vedenie školy alebo fakulty.
   Hľadajte aj e-maily od ESC Routra alebo helpdesku ESC.
2. **Ak účet nájdete a máte k nemu prístup,** skontrolujte zoznam používateľov a oprávneného zástupcu.
   Ak sa zmenil, aktualizujte ho. Kroky 1 až 5 potom môžete odškrtnúť a pokračujete krokom 6.
3. **Ak účet existuje, ale nikto z vás k nemu nemá prístup,** alebo ste interne nič nezistili,
   **nezakladajte zatiaľ nový účet.** Napíšte národnej agentúre na pavol.galas@saaic.sk. V spolupráci s tímom ESC
   zistíme, komu je účet pridelený, a ako ho prevziať. Novú registráciu odporúčame začať,
   až keď sa potvrdí, že pôvodný účet už neexistuje.
"""

PREDOSLA_REG_VYRIESENA = (
    "Predošlú registráciu v ESC Routri ste preverili a máte k účtu prístup. "
    "Pokračujte krokmi, ktoré ešte nemáte hotové."
)

SPOSOB_POMOC = (
    "Ide len o vydávanie ESC: zápis kariet do ESC Routra a doplnenie ESC loga s QR kódom na preukaz. "
    "Nezáleží na tom, kto preukazy fyzicky vyrába. Ak to za školu bude robiť dodávateľ, "
    "musí mať v ESC Routri vlastný účet a škola ho musí pridať vo svojom účte."
)

SPOSOBY = {
    "": "Zatiaľ nerozhodnuté",
    "vlastna": "Škola sama",
    "dodavatel": "Dodávateľ v mene školy",
}

PO_REGISTRACII_UVOD = """
Po aktivácii účtu sa škola rozhodne, či bude ESC vydávať sama, alebo tým poverí tretiu stranu, napr. dodávateľa
preukazov. Ide len o zápis kariet do ESC Routra a doplnenie ESC loga s QR kódom, nie o to, kto preukazy fyzicky
vyrába. Ak bude škola ESC vydávať sama, má na výber viacero spôsobov.

Podrobnejšie informácie k týmto krokom pripravujeme na **začiatok roka 2027**, prehľad nižšie je preto stručný.
Vhodný spôsob vydávania ESC závisí od podmienok každej školy, napríklad od jej informačného systému,
spôsobu výroby preukazov či spolupráce s dodávateľom. Odporúčame preto už teraz preštudovať dokumentáciu ESC
a podľa vlastných podmienok si zvoliť postup, ktorým splníte požiadavky smernice č. 48/2026. Všetka dokumentácia
je verejne dostupná, kľúčové dokumenty nájdete na vedľajšej karte „Dokumenty a webinár“. My vás budeme priebežne
informovať a s otázkami vám radi pomôžeme.
"""

PO_REGISTRACII_VLASTNA = """
1. **Pridajte technického administrátora.** Len on môže vygenerovať API token.
2. **Vyberte spôsob vydávania ESC.** API sa odporúča stredným a veľkým školám, import CSV menším školám,
   webové rozhranie slúži najmä na testovanie.
3. **Vyskúšajte si postup v testovacom prostredí** (sandbox). Nenahrávajte doň skutočné osobné údaje.
4. **Pripravte identifikátory.** Každému študentovi prideľte ESI (európsky identifikátor študenta) a každej karte ESCN (číslo karty).
5. **Upravte dizajn preukazu.** Doplňte ESC logo s QR kódom podľa grafického manuálu.
"""

PO_REGISTRACII_DODAVATEL = """
1. **Dodávateľ potrebuje v Routri vlastný účet** typu „third-party processor“. Registruje sa s identifikačným číslom pre DPH, nie s PIC.
2. **Škola pridá dodávateľa vo svojom účte.** Bez tohto prepojenia dodávateľ nemôže karty vydávať ani spravovať.
3. **Oprávnený zástupca školy prijme aktualizovanú dohodu JCA** s údajmi dodávateľa. Dodávateľ sám dohodu JCA neprijíma.
4. **Uzavrite s dodávateľom zmluvu o spracúvaní osobných údajov.**
5. **Určite pravidlo pre ESI.** Za identifikátor študenta zodpovedá škola, aj keď ho technicky nahráva dodávateľ.

Registráciu školy dodávateľ urobiť nemôže. Kroky 1 až 5 registrácie musí vždy vykonať škola.
"""

NA_PREUKAZE = """
**Na preukaze:** ESC logo, ktoré tvorí QR kód, vlajka EÚ a text „European Student Card“.
Podľa smernice č. 48/2026 sa logo a QR kód ESC uvádzajú na prednej strane čipovej karty alebo na prvej strane
virtuálnej karty a ich umiestnenie musí spĺňať pravidlá Európskej komisie.
QR kód má mať aspoň 15 × 15 mm. Proporcie loga sa nesmú meniť.

**Do Routra:** ESI, ESCN, PIC školy, meno a e-mail držiteľa, dátum platnosti karty, stupeň štúdia a typ karty.

ESI sa na preukaz netlačí.
"""

WEBINAR = """
**10. december 2026 · online.** Tím ESC predstaví európsky študentský preukaz, naživo ukáže vydávanie kariet
v ESC Routri a odpovie na otázky.

[Čas a registrácia na stránke Európskej komisie](https://erasmus-plus.ec.europa.eu/european-student-card-initiative/events/european-student-card-training-webinars)
"""

ODKAZY = [
    ("Smernica MŠVVaM SR č. 48/2026 o preukaze študenta (RAR)", "https://www.minedu.sk/data/att/76f/37500.ecbbb2.rar", "Použitie, štruktúra údajov a technické vyhotovenie preukazu študenta vrátane povinných prvkov ESC. Súbor je komprimovaný archív RAR."),
    ("ESC Router", "https://router.europeanstudentcard.eu/", "Prihlásenie a registrácia školy."),
    ("Videonávod k ESC Routru (YouTube)", "https://youtu.be/l7iecGtKQQc", "Oficiálny návod Európskej komisie v angličtine, od registrácie po prácu s kartami. Rozhranie sa môže od videa mierne líšiť."),
    ("Ako začať s ESC", "https://erasmus-plus.ec.europa.eu/european-student-card-initiative/card/get-started", "Oficiálny postup registrácie a videonávod (v angličtine)."),
    ("Podmienky používania ESC", "https://erasmus-plus.ec.europa.eu/european-student-card-initiative/card/how-to-join/terms-conditions", "Kto môže školu registrovať a aké má povinnosti."),
    ("Všeobecné špecifikácie ESC (PDF)", "https://ec.europa.eu/assets/eac/erasmus-plus/student-card/esc-general-specs-05122025.pdf", "Čo je ESC, registrácia, vydávanie a správa kariet."),
    ("Technické špecifikácie ESC (PDF)", "https://ec.europa.eu/assets/eac/erasmus-plus/student-card/esc-technical-specs-05122025.pdf", "API, import CSV, ESI, ESCN, QR kód, sandbox."),
    ("Grafický manuál ESC loga (PDF)", "https://ec.europa.eu/assets/eac/erasmus-plus/student-card/esc-graphic-charter_v4-apr26.pdf", "Ako umiestniť ESC logo na existujúci preukaz."),
    ("Helpdesk ESC", "https://esci-sd.atlassian.net/servicedesk/customer/portal/8", "Otázky k registrácii a práci v ESC Routri môžete adresovať priamo tímu ESC Európskej komisie."),
]

OTAZKY = [
    ("Je ESC ďalší, samostatný preukaz popri preukaze študenta?", "Nie. Študent bude mať aj naďalej jeden preukaz študenta, či už čipovú kartu, alebo virtuálnu kartu v mobile. Prvky ESC (logo s QR kódom) sa stanú jeho súčasťou a karta sa zaregistruje v ESC Routri. Formálne pôjde o nové preukazy, pretože budú vydané podľa smernice č. 48/2026, ktorá upravuje aj ich technické vyhotovenie. Samostatnú „európsku“ kartu však škola nevydáva."),
    ("Musí registráciu urobiť rektor osobne?", "Nie. Stačí osoba, ktorú škola podľa svojich pravidiel poverí konať v jej mene. Poverenie odporúčame mať písomne."),
    ("Potrebujeme účet, ktorým bola škola registrovaná v systémoch Európskej komisie?", "Nie. Stačí osobný účet EU Login alebo MyAcademicID oprávneného zástupcu. Ak ho nemá, vytvorí si nový."),
    ("Môže registráciu za školu urobiť dodávateľ preukazov?", "Nie. Škola sa registruje sama a právne dokumenty prijíma jej oprávnený zástupca. Dodávateľa škola pridá až po aktivácii svojho účtu."),
    ("Kto prideľuje ESI?", "Škola. Odporúčame používať rovnaký identifikátor ako v Erasmus Without Paper a pri prihlasovaní cez MyAcademicID."),
    ("Ako sa ESC overuje?", "Naskenovaním QR kódu bežným smartfónom. Zobrazí sa stránka Routra s informáciou, či je karta platná."),
    ("Čo ak už naša škola v ESC Routri účet má?", "Nezakladajte nový. Preverte interne, kto účet spravuje (zahraničné oddelenie, CIT, pracovisko preukazov). Ak to nezistíte, obráťte sa na národnú agentúru (pavol.galas@saaic.sk) – pomôžeme vám v spolupráci s tímom ESC účet prevziať."),
    ("Čo ak sa účet dlho nepoužíva?", "Účet, ku ktorému nebola 12 mesiacov priradená žiadna karta, sa odstráni. Registráciu načasujte tak, aby na ňu nadviazalo vydávanie preukazov."),
]

HELPDESK_URL = "https://esci-sd.atlassian.net/servicedesk/customer/portal/8"

KAM_S_OTAZKAMI_NA = (
    "So **všeobecnými otázkami** k ESC a k registrácii sa môžete obrátiť na národnú agentúru: pavol.galas@saaic.sk."
)
KAM_S_OTAZKAMI = (
    "Ak máte **špecifickejšie, praktické alebo technické otázky**, najrýchlejšie bude obrátiť sa priamo "
    "na **helpdesk ESC** Európskej komisie."
)

KONTAKT = (
    "Všeobecné otázky: pavol.galas@saaic.sk · národná agentúra SAAIC, Digital Contact Point pre program Erasmus+. "
    f"Špecifickejšie, praktické alebo technické otázky: [helpdesk ESC]({HELPDESK_URL}) Európskej komisie."
)
