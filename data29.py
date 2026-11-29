# data29.py — story data for news-image-20261129 (Sunday 29 November 2026)
# Written fresh in this session. Every number was verified against two
# independent sources (see RESEARCH.md) before drawing. Date discipline:
# only events that happened, or were first reported, on 29 Nov 2026 are
# stories; everything else is fenced into DATE CHECK below.
# Regions: Europe, East Asia, Middle East, Latin America, Oceania,
# North America, South Asia, Africa, SE Asia, Global.

DATE_LINE = "SUNDAY 29 NOVEMBER 2026"
SUBHEAD = ("SPAIN VOTES  ·  HORMUZ MINES HIT AGAIN  ·  "
           "PAKISTAN TROOPS TO SAUDI")

LEADS = [
    {
        "n": 1, "region": "Europe", "art": "ballot",
        "kicker": "SPAIN — SNAP ELECTION",
        "headline": "Spain votes as far right nears power",
        "deck": "Turnout 45.7% by 14:00, up 5 points; final polls put "
                "PP first, Vox ~18%.",
        "banner": "TURNOUT 45.7% · PP ~31% · VOX ~18%",
        "source": "El País · France 24",
        "pin": (-3.7, 40.4),  # Madrid
    },
    {
        "n": 2, "region": "Middle East", "art": "tanker",
        "kicker": "STRAIT OF HORMUZ — DAY 18 OF WAR",
        "headline": "Two more tankers hit Hormuz mines",
        "deck": "IRGC: supertanker with 2m barrels struck; rial hits "
                "record 3m to the dollar.",
        "banner": "2 TANKERS MINED · RIAL 3,000,000/$",
        "source": "Xinhua · Anadolu",
        "pin": (56.3, 26.5),  # Strait of Hormuz
    },
    {
        "n": 3, "region": "Middle East", "art": "troops",
        "kicker": "PAKISTAN — TO SAUDI ARABIA",
        "headline": "Pakistan sends troops to defend Saudi",
        "deck": "First deployment under the Mecca pact as Houthi "
                "strikes on refineries go on.",
        "banner": "FIRST TROOPS UNDER MECCA PACT",
        "source": "AP · Al Jazeera",
        "pin": (46.7, 24.7),  # Riyadh
    },
]

PANELS = [
    {"n": 4, "region": "Middle East", "art": "handshake",
     "tag": "REPORTED",
     "headline": "Eisenkot ends unity talks, no deal",
     "line": "Netanyahu offered him first turn as PM; policy gaps "
             "too wide; deadline 6 Dec.",
     "source": "NPR · Euronews", "pin": (35.2, 31.8)},
    {"n": 5, "region": "Europe", "art": "drone", "tag": "REPORTED",
     "headline": "Russia hits substations in 5 regions",
     "line": "Overnight strikes kill 1 in Odesa; girl, 14, pulled "
             "alive in Zaporizhzhia.",
     "source": "h.ua · CBS", "pin": (35.2, 47.8)},
    {"n": 6, "region": "SE Asia", "art": "blast", "tag": "REPORTED",
     "headline": "Myanmar toll passes 70 in 2 days",
     "line": "AP: strikes hit wedding, market, school; 21 killed at "
             "wedding, 24 in Mrauk-U.",
     "source": "AP · AFP", "pin": (97.1, 19.9)},
    {"n": 7, "region": "Africa", "art": "cross", "tag": "OFFICIAL",
     "headline": "Ebola deaths pass 6,000 in Congo",
     "line": "Worst outbreak on record; a newborn survives in a "
             "treatment centre.",
     "source": "Al Jazeera · Straits Times", "pin": (29.2, -1.7)},
    {"n": 8, "region": "Europe", "art": "hack", "tag": "OFFICIAL",
     "headline": "UK welfare systems still offline",
     "line": "DWP confirms deliberate cyberattack; portals down 48h+; "
             "payments continue.",
     "source": "AP · ITV", "pin": (-0.1, 51.5)},
    {"n": 9, "region": "North America", "art": "note", "tag": "OFFICIAL",
     "headline": "Beach Boys' Mike Love dies at 85",
     "line": "Co-founder died Sat night, announced Sun; hits include "
             "Good Vibrations.",
     "source": "AV Club · BBC", "pin": (-118.7, 34.0)},
    {"n": 10, "region": "Europe", "art": "vote", "tag": "OFFICIAL",
     "headline": "Swiss ease arms exports, 54.3% yes",
     "line": "Sales to 36 Western states allowed even at war; loud "
             "fireworks banned.",
     "source": "BBC · Le Monde", "pin": (7.4, 46.9)},
    {"n": 11, "region": "East Asia", "art": "coin", "tag": "REPORTED",
     "headline": "Binance hack blamed on N Korea",
     "line": "$6.3bn taken in minutes; World Liberty token fell over "
             "50%.",
     "source": "Yonhap · CNBC", "pin": (125.8, 39.0)},
    {"n": 12, "region": "Middle East", "art": "oil", "tag": "REPORTED",
     "headline": "OPEC+ to hold output; Brent $90.84",
     "line": "Brent down 21.2% in a month; stocks rally as oil "
             "slides.",
     "source": "Straits Times · The National", "pin": (16.4, 48.2)},
    {"n": 13, "region": "South Asia", "art": "march", "tag": "REPORTED",
     "headline": "2 dead in Bangladesh pre-vote clashes",
     "line": "Awami League and BNP supporters clash as Hasina says "
             "she will return.",
     "source": "SCMP · Al Jazeera", "pin": (90.4, 23.8)},
    {"n": 14, "region": "Europe", "art": "boat", "tag": "OFFICIAL",
     "headline": "Crete rescues about 1,000 migrants",
     "line": "Greece calls past 48 hours the hardest of the year; "
             "boats leave Libya.",
     "source": "France 24 · SCMP", "pin": (25.1, 35.3)},
    {"n": 15, "region": "Europe", "art": "ball", "tag": "OFFICIAL",
     "headline": "Derby drawn; Spurs win at Sunderland",
     "line": "Everton 1–1 Liverpool; Maddison x2, Spurs 2–0; "
             "Bournemouth win 11th.",
     "source": "AFP · BBC Sport", "pin": (-1.4, 54.9)},
]

DIGEST = [
    ("Gaza: MSF demands accountability for clinic strike",
     "Guardian · CBC", "Middle East"),
    ("West Bank: settler assault; first death penalty bid",
     "France 24 · Al Jazeera", "Middle East"),
    ("Taiwan final: DPP gains, KMT keeps Taipei",
     "BBC · Guardian", "East Asia"),
    ("China: reunification 'cannot be stopped'",
     "Al Jazeera · The Hindu", "East Asia"),
    ("Measles deaths hit historic low, WHO says",
     "Africanews · The Hindu", "Global"),
    ("Sudan: drones kill 14 civilians in W Kordofan",
     "The Hindu", "Africa"),
    ("Balochistan: 11 coal miners abducted, killed",
     "The Hindu · BBC Urdu", "South Asia"),
    ("Georgia: tens of thousands rally for EU path",
     "Tagesschau", "Europe"),
    ("Yemen: gunmen hijack ship off Balhaf, leave",
     "AFP", "Middle East"),
    ("Libya: Russian flotilla turns back after hit",
     "Africanews", "Africa"),
    ("Honduras: bus crash kills at least 9, 28 hurt",
     "Reuters", "Latin America"),
    ("S Korea: rescue after ships collide off Incheon",
     "Yonhap", "East Asia"),
    ("Indonesia: boy, 12, rescued from 30m borehole",
     "Al Jazeera", "SE Asia"),
    ("Japan: births rise for first time in 11 years",
     "Japan Times · Yonhap", "East Asia"),
    ("Laos leaves UN least-developed list",
     "SCMP", "SE Asia"),
    ("Palmeiras win Libertadores; Son scores twice",
     "FIFA · Yonhap", "Latin America"),
    ("Russell takes Qatar GP pole; Antonelli 2nd",
     "Guardian · Al Jazeera", "Middle East"),
    ("England win T20 series 3–1 in Australia",
     "BBC Sport · Sky", "Oceania"),
    ("Márquez ends MotoGP career with 2nd place",
     "BBC Sport · Al Jazeera", "Europe"),
    ("Shiffrin 2nd on Killington return",
     "CBC · Guardian", "North America"),
    ("UN rapporteur in Mexico after Costa Rica bars her",
     "BBC · Guardian", "Latin America"),
    ("8 nations urge Palestinian vote in early 2027",
     "RFI · Le Monde", "Middle East"),
]

KPI = [
    ("45.7% TURNOUT", "SPAIN BY 14:00"),
    ("3,000,000 RIALS", "PER DOLLAR"),
    ("$90.84 BRENT", "OIL, −21% / MO"),
    ("6,000+ DEAD", "EBOLA IN CONGO"),
    ("70+ KILLED", "MYANMAR STRIKES"),
    ("$6.3BN HACK", "BINANCE"),
]

TIMELINE = [
    ("03:53", "Tanker hits mine, Hormuz"),
    ("10:54", "Russia hits 5 substations"),
    ("11:46", "Netanyahu–Eisenkot talk"),
    ("14:00", "Spain turnout 45.7%"),
    ("14:25", "Pakistan troops sent"),
    ("15:36", "Mike Love dies, 85"),
    ("19:00", "Spain polls close"),
]

DATE_CHECK = [
    ("Duterte trial opens Mon 30 Nov", "Mon 30 Nov"),
    ("Victoria landslide", "Sat 28 Nov"),
    ("Kunar school blast, 10 killed", "Sat 28 Nov"),
    ("El Niño floods, 34 dead", "Sat 28 Nov"),
    ("LA quake 5.0, LAX windows shatter", "Sat 28 Nov"),
    ("Falklands tribunal 18–3", "Sat 28 Nov"),
    ("Lakenheath drones", "13 Nov; rep. 28 Nov"),
    ("DEA tip-line complaint", "Fri 27 Nov"),
    ("United Fidelity Bank shut", "Fri 27 Nov"),
    ("Bronson Reed dies, 38", "Fri 27 Nov"),
    ("Norse Atlantic bankrupt", "Fri 27 Nov"),
    ("Uganda Ebola vaccine trial begins", "Fri 27 Nov"),
]

REGION_BAR_ORDER = ["Europe", "East Asia", "Middle East", "Latin America",
                    "Oceania", "North America", "South Asia", "Africa",
                    "SE Asia", "Global"]


def all_stories():
    return LEADS + PANELS + [
        {"region": r} for (_, _, r) in DIGEST
    ]


def region_counts():
    from collections import Counter
    c = Counter(s["region"] for s in all_stories())
    return {r: c.get(r, 0) for r in REGION_BAR_ORDER}


def validate():
    assert len(LEADS) == 3, "need 3 leads"
    assert len(PANELS) == 12, "need 12 panels"
    assert len(DIGEST) == 22, "need 22 digest lines"
    assert len(LEADS) + len(PANELS) + len(DIGEST) == 37
    for L in LEADS:
        assert len(L["deck"]) <= 90, f"lead deck too long: {L['deck']}"
        assert len(L["banner"]) <= 40, f"banner too long: {L['banner']}"
        assert L["source"]
    for p in PANELS:
        assert len(p["headline"]) <= 48, f"panel headline too long: {p['headline']}"
        assert len(p["line"]) <= 90, f"panel line too long: {p['line']}"
        assert p["tag"] in ("CLAIM", "REPORTED", "OFFICIAL")
    for (t, s, r) in DIGEST:
        assert len(t) <= 52, f"digest too long: {t}"
        assert s and r
    assert len(KPI) == 6
    assert len(TIMELINE) == 7
    pins = [s["pin"] for s in LEADS + PANELS]
    assert len(pins) == 15
    assert len({s["n"] for s in LEADS + PANELS}) == 15
    counts = region_counts()
    assert sum(counts.values()) == 37
    assert len([r for r, v in counts.items() if v]) == 10
    return counts


if __name__ == "__main__":
    print(validate())
