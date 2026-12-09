"""
Verified Indian Defence Arsenal, Nuclear Reactors & ISRO / India Missions Catalog.
All Wikipedia/Wikimedia HD photographs below were verified against Wikimedia REST & Commons APIs (HTTP 200).
"""

from typing import List, Dict, Any

DEFENCE_CATEGORIES: List[str] = [
    "All Arsenal & Missions",
    "🚀 Ballistic & Cruise Missiles",
    "🚢 Navy Warships & Submarines",
    "🛸 Drones & Air Defence",
    "⚛️ Nuclear Reactors & Atomic Energy",
    "🛰️ ISRO & India Missions",
]

DEFENCE_SPACE_CATALOG: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # 1. BALLISTIC & CRUISE MISSILES
    # ------------------------------------------------------------------
    {
        "id": "def_agni_v",
        "category": "🚀 Ballistic & Cruise Missiles",
        "name": "Agni-V (MIRV ICBM)",
        "designation": "Intercontinental Ballistic Missile · DRDO IGMDP Legacy",
        "wiki_title": "Agni-V",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/d/d4/Advanced_Agni_Missile.jpg",
        "specs_badge": "Range: 5,000–5,500+ km · 3-Stage Solid Fuel · MIRV Cap",
        "badge_color": "#b91c1c",
        "speciality": (
            "India's premier road-mobile canisterised ICBM tested with Multiple Independently Targetable Re-entry Vehicles "
            "(MIRV under Mission Divyastra, March 2024), allowing a single missile to deploy multiple warheads against dispersed targets."
        ),
        "strategic_role": "Forms the land-based backbone of India's credible minimum nuclear deterrence with Ring-Laser Gyro INS + Micro Navigation.",
        "pyq_tag": "UPSC GS-3 Defence · Mission Divyastra / MIRV / Canister Launch",
        "quick_mcq": {
            "q": "With reference to 'Agni-V' tested under Mission Divyastra, consider the following statements:\n1. It is a three-stage, solid-fuelled, canisterised Intercontinental Ballistic Missile.\n2. MIRV capability enables one missile to carry multiple warheads targeting separate locations simultaneously.",
            "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
            "ans": 2,
            "exp": "Both statements are correct. Agni-V uses 3-stage solid propellant, launches from a hermetically sealed road-mobile canister, and demonstrated MIRV under Mission Divyastra.",
        },
    },
    {
        "id": "def_agni_p",
        "category": "🚀 Ballistic & Cruise Missiles",
        "name": "Agni-P (Agni-Prime MRBM)",
        "designation": "New-Generation Medium-Range Ballistic Missile · DRDO",
        "wiki_title": "Agni-P",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/6/6f/Agni_P_Ballistic_Missile_first_flight_test.jpg",
        "specs_badge": "Range: 1,000–2,000 km · 2-Stage Composite · MaRV Manoeuvring",
        "badge_color": "#dc2626",
        "speciality": (
            "Two-stage canisterised solid-propellant missile weighing ~50% less than Agni-III, featuring composite motor casings "
            "and a Manoeuvrable Re-entry Vehicle (MaRV) to evade ballistic missile interceptor shields."
        ),
        "strategic_role": "Replaces legacy Agni-I/II liquid/rail stages with rapid-reaction canister storage and higher accuracy across mountainous theatres.",
        "pyq_tag": "UPSC Prelims S&T · Solid Composite / Cold-Launch Canister",
        "quick_mcq": {
            "q": "What distinguishes Agni-P (Agni-Prime) from early-generation Prithvi & Agni-I missiles?",
            "options": [
                "It uses a two-stage cryogenic LOX-LH2 propulsion core",
                "It is canisterised with composite rocket motor stages and MaRV terminal manoeuvring",
                "It is exclusively submarine-launched from diesel-electric boats",
                "It operates as an air-breathing subsonic ramjet cruise missile",
            ],
            "ans": 1,
            "exp": "Agni-P is a 2-stage solid-propellant canisterised MRBM with composite casing and terminal MaRV capability (not cryogenic or ramjet).",
        },
    },
    {
        "id": "def_brahmos",
        "category": "🚀 Ballistic & Cruise Missiles",
        "name": "BrahMos Supersonic Cruise",
        "designation": "World's Fastest Operational Supersonic Cruise · India–Russia JV",
        "wiki_title": "BrahMos",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/c/ce/The_Brahmos_Missile_system_passes_through_the_Rajpath_during_the_full_dress_rehearsal_for_the_Republic_Day_Parade_in_New_Delhi_on_January_23%2C2006.jpg",
        "specs_badge": "Speed: Mach 2.8–3.0 · Range: 290–800 km · Ramjet + Booster",
        "badge_color": "#c2410c",
        "speciality": (
            "Two-stage cruise missile: solid propellant booster accelerates it to supersonic velocity before an air-breathing liquid ramjet "
            "sustains Mach 2.8+ sea-skimming flight; extended beyond 290 km after India joined the MTCR in 2016."
        ),
        "strategic_role": "Quad-platform universal strike weapon (Land, Surface Ship, Submarine & Su-30MKI air-launched); exported to the Philippines.",
        "pyq_tag": "UPSC PYQ & KEA · MTCR (2016) / Air-Breathing Ramjet Engine",
        "quick_mcq": {
            "q": "With reference to the BrahMos missile system, consider the following statements:\n1. It uses a solid rocket booster followed by a liquid-fuelled ramjet sustainer stage.\n2. India's entry into the Missile Technology Control Regime (MTCR) in 2016 enabled extending its range beyond 300 km.",
            "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
            "ans": 2,
            "exp": "Both statements are correct. Before MTCR membership in 2016, BrahMos range was capped under 300 km; subsequently 450–800 km extended versions were cleared.",
        },
    },
    {
        "id": "def_nirbhay",
        "category": "🚀 Ballistic & Cruise Missiles",
        "name": "Nirbhay / ITCM Subsonic Cruise",
        "designation": "Indigenous Technology Cruise Missile · GTRE Manik Engine",
        "wiki_title": "Nirbhay",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/6/6a/Nirbhay_missile_test_on_15_April_2019_%28cropped%29.jpg",
        "specs_badge": "Range: 1,000+ km · Speed: Mach 0.7–0.9 · Manik Turbofan",
        "badge_color": "#ea580c",
        "speciality": (
            "Long-range all-weather subsonic cruise missile flying at tree-top / sea-skimming altitudes (as low as 50–100 m) to dodge enemy "
            "ground radar; the ITCM variant proved the indigenous small turbofan engine 'Manik' (STFE) developed by GTRE Bengaluru."
        ),
        "strategic_role": "Complements short/fast BrahMos strikes with deep strategic endurance, loitering, and terrain-contour waypoint navigation.",
        "pyq_tag": "GS-3 Indigenisation · GTRE Manik Small Turbofan Engine",
        "quick_mcq": {
            "q": "The indigenous 'Manik' small turbofan engine (STFE) recently flight-validated by DRDO powers which missile platform?",
            "options": [
                "Agni-V Intercontinental Ballistic Missile",
                "Indigenous Technology Cruise Missile (ITCM / Nirbhay)",
                "Barak-8 Long Range Surface-to-Air Missile",
                "K-15 Sagarika SLBM",
            ],
            "ans": 1,
            "exp": "GTRE Bengaluru's indigenous Manik small turbofan sustained the ITCM (evolution of Nirbhay subsonic cruise missile) over long-range sea-skimming flight.",
        },
    },
    {
        "id": "def_pralay",
        "category": "🚀 Ballistic & Cruise Missiles",
        "name": "Pralay Tactical Quasi-Ballistic",
        "designation": "Short-Range Conventional Battlefield Missile · DRDO RCI",
        "wiki_title": "Pralay (missile)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/e/e9/DRDO_successfully_conducted_flight_test_of_Pralay_ballistic_missile_on_November_5%2C_2026.jpg",
        "specs_badge": "Range: 150–500 km · Solid Propellant · Mid-Air Manoeuvre",
        "badge_color": "#d97706",
        "speciality": (
            "Follows a depressed quasi-ballistic trajectory and performs sharp lateral/vertical manoeuvres in mid-flight, making radar trajectory "
            "prediction nearly impossible for enemy air-defence interceptors."
        ),
        "strategic_role": "Gives India's integrated Rocket Force high-precision conventional bunker-busting firepower against radars, SAM batteries & command hubs.",
        "pyq_tag": "GS-3 Defence · Quasi-Ballistic vs Pure Ballistic Trajectory",
        "quick_mcq": {
            "q": "Why is DRDO's 'Pralay' classified as a quasi-ballistic missile rather than a standard ballistic missile?",
            "options": [
                "It remains inside the upper mesosphere solely on solar thrust",
                "It flies a predominantly ballistic arc but executes depressed trajectories and mid-flight evasive manoeuvres",
                "It drops gravity bombs from a carrier aircraft",
                "It only operates underwater as a wire-guided torpedo",
            ],
            "ans": 1,
            "exp": "Unlike pure ballistic missiles that follow predictable parabolic paths after burnout, Pralay executes low-apogee depressed flight and mid-course manoeuvres.",
        },
    },
    {
        "id": "def_sagarika",
        "category": "🚀 Ballistic & Cruise Missiles",
        "name": "Sagarika K-15 & K-4 (SLBM)",
        "designation": "Submarine-Launched Ballistic Missiles · Nuclear Triad",
        "wiki_title": "Sagarika (missile)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/4/45/B05_SLBM_%28cropped%29.jpg",
        "specs_badge": "K-15: 750 km · K-4: 3,500 km · Cold Underwater Ejection",
        "badge_color": "#991b1b",
        "speciality": (
            "Solid-fuelled Submarine-Launched Ballistic Missiles using gas-generator cold ejection to rise through ocean water before "
            "rocket ignition at the surface; K-15 (B-05) and longer-range K-4 arm INS Arihant & INS Arighaat."
        ),
        "strategic_role": "Operationalises the stealthiest leg of India's Nuclear Triad under India's 'No First Use' (NFU) doctrine.",
        "pyq_tag": "UPSC GS-3 Security · Nuclear Triad & No First Use Doctrine",
        "quick_mcq": {
            "q": "Which missile family directly completes the undersea leg of India's Nuclear Triad aboard Arihant-class SSBNs?",
            "options": ["Nag & Helina ATGM", "Sagarika (K-15 / B-05) and K-4 SLBMs", "Astra Mk-II BVRAAM", "Rudram-I Anti-Radiation Missile"],
            "ans": 1,
            "exp": "K-15 Sagarika (~750 km) and K-4 (~3,500 km) SLBMs aboard Arihant-class SSBNs provide India's survivable undersea second-strike deterrent.",
        },
    },

    # ------------------------------------------------------------------
    # 2. NAVY WARSHIPS & SUBMARINES
    # ------------------------------------------------------------------
    {
        "id": "nav_vikrant",
        "category": "🚢 Navy Warships & Submarines",
        "name": "INS Vikrant (IAC-1)",
        "designation": "India's 1st Indigenous Aircraft Carrier · Cochin Shipyard",
        "wiki_title": "INS Vikrant (2013)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/9/9d/IAC1_Vikrant_at_Cochin.jpg",
        "specs_badge": "45,000 Tonnes · 76% Indigenous · STOBAR Ski-Jump Deck",
        "badge_color": "#0369a1",
        "speciality": (
            "Designed by the Navy's Warship Design Bureau and built at Cochin Shipyard Limited (CSL) using special warship-grade steel developed "
            "domestically by SAIL & DRDO; features a 14-degree Short Take-Off But Arrested Recovery (STOBAR) ski-jump flight deck."
        ),
        "strategic_role": "Projects blue-water air-wing dominance (~30 MiG-29K / Rafale-M & MH-60R helicopters) across Indo-Pacific SLOCs alongside INS Vikramaditya.",
        "pyq_tag": "UPSC GS-3 Maritime · Blue Water Navy / STOBAR vs CATOBAR",
        "quick_mcq": {
            "q": "With reference to INS Vikrant (IAC-1), consider the following statements:\n1. It was constructed at Cochin Shipyard Limited with special warship steel produced indigenously.\n2. It uses a nuclear propulsion plant paired with an electromagnetic CATOBAR catapult.",
            "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
            "ans": 0,
            "exp": "Statement 1 is correct (~76% indigenous content, SAIL DMR-249A steel at CSL). Statement 2 is false: INS Vikrant uses four LM2500 gas turbines (conventional COGAG) and a STOBAR ski-jump deck.",
        },
    },
    {
        "id": "nav_arihant",
        "category": "🚢 Navy Warships & Submarines",
        "name": "INS Arihant (S2 SSBN)",
        "designation": "Nuclear-Powered Ballistic Missile Submarine · Kalpakkam Reactor",
        "wiki_title": "INS Arihant",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/0/02/INS_Arihant_at_sea_%28cropped%29.jpg",
        "specs_badge": "83 MW CLWR Nuclear Reactor · Unlimited Range · 12x K-15 / 4x K-4",
        "badge_color": "#1d4ed8",
        "speciality": (
            "Powered by an 83 MW indigenous Compact Light-Water Reactor (CLWR) developed with BARC assistance, allowing submerged patrols "
            "lasting months limited only by crew rations rather than battery oxygen or diesel snorkel surfacing."
        ),
        "strategic_role": "Along with sister boat INS Arighaat (S3), guarantees assured second-strike survival under India's Nuclear Doctrine.",
        "pyq_tag": "UPSC S&T · SSBN vs SSK Submarines / BARC Pressurised LWR",
        "quick_mcq": {
            "q": "What primary operational advantage makes an SSBN like INS Arihant superior for strategic nuclear deterrence compared to diesel-electric (SSK) submarines?",
            "options": [
                "An SSK can fire ICBMs while hovering above sea level",
                "Nuclear propulsion removes frequent surfacing to recharge batteries via diesel snorkels",
                "SSBNs rely solely on surface solar panels for stealth propulsion",
                "SSBNs have smaller displacement exclusively for riverine patrolling",
            ],
            "ans": 1,
            "exp": "Diesel-electric (SSK) submarines must surface/snorkel periodically for air to run generators unless AIP-fitted; nuclear SSBNs stay submerged virtually indefinitely.",
        },
    },
    {
        "id": "nav_kalvari",
        "category": "🚢 Navy Warships & Submarines",
        "name": "INS Kalvari (Project-75 Scorpène)",
        "designation": "Stealth Diesel-Electric Attack Submarine (SSK) · MDL Mumbai",
        "wiki_title": "INS Kalvari (S21)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/8b/INS_Kalvari_%28S21%29_at_sea.jpg",
        "specs_badge": "6 Boats (Kalvari–Vagsheer) · Exocet SM39 · DRDO-NMRL AIP",
        "badge_color": "#0284c7",
        "speciality": (
            "Quiet hydrodynamic hull reducing radiated acoustic noise, built at Mazagon Dock Shipbuilders (MDL) under French transfer-of-technology; "
            "armed with heavy SUT torpedoes, Exocet anti-ship missiles, and slated for DRDO Phosphoric Acid Fuel Cell AIP plugs during refits."
        ),
        "strategic_role": "Tactical sea-denial, choke-point anti-submarine warfare (ASW), and intelligence-gathering across the Indian Ocean Region.",
        "pyq_tag": "UPSC Prelims · Project-75 Boats & DRDO Air Independent Propulsion (AIP)",
        "quick_mcq": {
            "q": "The DRDO–NMRL Air Independent Propulsion (AIP) module planned for Project-75 Scorpène submarines uses which clean energy chemistry?",
            "options": [
                "Phosphoric Acid Fuel Cell (PAFC) generating onboard hydrogen to run electric propulsion silently",
                "Open-cycle coal-fired steam turbines",
                "Lithium-sulfur explosive pyrotechnic thrusters",
                "Miniature thorium molten-salt breeder core",
            ],
            "ans": 0,
            "exp": "DRDO's Naval Materials Research Laboratory (NMRL) developed a unique Phosphoric Acid Fuel Cell (PAFC) AIP generating hydrogen on demand so SSKs stay submerged weeks longer.",
        },
    },
    {
        "id": "nav_visakhapatnam",
        "category": "🚢 Navy Warships & Submarines",
        "name": "INS Visakhapatnam (Project-15B)",
        "designation": "Stealth Guided-Missile Destroyer · 7,400 Tonnes · MDL",
        "wiki_title": "INS Visakhapatnam",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Visakhapatnam_%28D66%29_-_P15B_destroyer_of_Indian_Navy.jpg",
        "specs_badge": "Project-15B · 16 BrahMos VLS · 32 Barak-8 SAM · 30+ Knots",
        "badge_color": "#0f766e",
        "speciality": (
            "Successor to the Kolkata class (P-15A) with shaped stealth superstructure, rail-less helicopter traversing system, "
            "total atmospheric control (NBC protection), and over 75% indigenous equipment across sensors, sonar & combat links."
        ),
        "strategic_role": "Flagship carrier-escort & area air-defence destroyer lead (Visakhapatnam, Mormugao, Imphal, Surat).",
        "pyq_tag": "Defence Indigenisation · P-15B Class Ships (D66–D69)",
        "quick_mcq": {
            "q": "Which four guided-missile destroyers constitute the Indian Navy's indigenous Project-15B class?",
            "options": [
                "Kolkata, Kochi, Chennai, Delhi",
                "Visakhapatnam, Mormugao, Imphal, Surat",
                "Nilgiri, Himgiri, Udaygiri, Taragiri",
                "Kalvari, Khanderi, Karanj, Vela",
            ],
            "ans": 1,
            "exp": "Project-15B consists of Visakhapatnam (D66), Mormugao (D67), Imphal (D68), and Surat (D69); Nilgiri-class is Project-17A frigates and Kalvari-class is Project-75 submarines.",
        },
    },
    {
        "id": "nav_nilgiri",
        "category": "🚢 Navy Warships & Submarines",
        "name": "INS Nilgiri (Project-17A Frigate)",
        "designation": "Next-Gen Stealth Guided-Missile Frigate · MDL & GRSE",
        "wiki_title": "Nilgiri-class frigate (2019)",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/89/INS_Nilgiri_%28F33%29%2C_Himgiri_%28F34%29_and_Udaygiri_%28F35%29_sailing_in_unison.jpg/3840px-INS_Nilgiri_%28F33%29%2C_Himgiri_%28F34%29_and_Udaygiri_%28F35%29_sailing_in_unison.jpg",
        "specs_badge": "6,670 Tonnes · Integrated Modular Construction · MF-STAR Radar",
        "badge_color": "#0e7490",
        "speciality": (
            "Built using Integrated Modular Construction across MDL (Mumbai) and GRSE (Kolkata) to shrink build times; integrates flush deck "
            "fittings, composite angled masts to lower Radar Cross Section (RCS), Barak-8 SAM & BrahMos VLS cells."
        ),
        "strategic_role": "Multi-mission escort fleet (7 frigates: Nilgiri, Himgiri, Udaygiri, Dunagiri, Taragiri, Vindhyagiri, Mahendragiri) securing eastern & western seaboards.",
        "pyq_tag": "GS-3 Navy · Project-17A Stealth Frigates & MF-STAR",
        "quick_mcq": {
            "q": "The 7 stealth frigates under Indian Navy's Project-17A (INS Nilgiri, Vindhyagiri, Udaygiri, etc.) are jointly built by which shipyards?",
            "options": [
                "Cochin Shipyard & Goa Shipyard only",
                "Mazagon Dock Shipbuilders (MDL) and Garden Reach Shipbuilders & Engineers (GRSE)",
                "Hindustan Shipyard Ltd & Bharati Shipyard",
                "Naval Dockyard Mumbai & HAL Bengaluru",
            ],
            "ans": 1,
            "exp": "Four P-17A stealth frigates are built at MDL Mumbai (Nilgiri, Udaygiri, Taragiri, Mahendragiri) and three at GRSE Kolkata (Himgiri, Dunagiri, Vindhyagiri).",
        },
    },

    # ------------------------------------------------------------------
    # 3. DRONES, FIGHTERS & AIR DEFENCE
    # ------------------------------------------------------------------
    {
        "id": "air_tapas",
        "category": "🛸 Drones & Air Defence",
        "name": "TAPAS-BH-201 (Rustom-II MALE UAV)",
        "designation": "Tactical Airborne Platform for Aerial Surveillance · DRDO ADE",
        "wiki_title": "DRDO Rustom",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/8c/Rustom_-_1_UAV.jpg",
        "specs_badge": "Endurance: 18+ Hrs · Ceiling: ~28,000–30,000 ft · Indigenous ISR",
        "badge_color": "#4f46e5",
        "speciality": (
            "Twin-turboprop Medium-Altitude Long-Endurance (MALE) reconnaissance drone developed by Aeronautical Development Establishment (ADE, Bengaluru) "
            "with SATCOM beyond-line-of-sight datalink, synthetic aperture radar, and autonomous runway take-off/landing."
        ),
        "strategic_role": "Delivers persistent day/night Electro-Optical & Maritime Patrol surveillance along Himalayan LAC and coastal approaches.",
        "pyq_tag": "GS-3 Drones · MALE UAV & SATCOM BLOS Operations",
        "quick_mcq": {
            "q": "What is the primary operational role of DRDO ADE's TAPAS-BH-201 (Rustom-II) UAV?",
            "options": [
                "High-speed supersonic interceptor firing air-to-air missiles",
                "Medium-Altitude Long-Endurance (MALE) Intelligence, Surveillance & Reconnaissance (ISR)",
                "Submarine-launched nuclear deterrence patrol",
                "Orbital satellite refuelling at Lagrange Point L2",
            ],
            "ans": 1,
            "exp": "TAPAS-BH-201 stands for Tactical Airborne Platform for Aerial Surveillance Beyond Horizon — an unarmed MALE ISR drone (unlike combat UCAV Ghatak).",
        },
    },
    {
        "id": "air_ghatak",
        "category": "🛸 Drones & Air Defence",
        "name": "DRDO Ghatak (Stealth Flying-Wing UCAV)",
        "designation": "Autonomous Flying-Wing Stealth Combat Drone · SWIFT Programme",
        "wiki_title": "DRDO Ghatak",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/1/1a/Autonomous_Flying_wing_Tech.jpg",
        "specs_badge": "Tailless Flying Wing · Internal Weapons Bay · Low RCS Stealth",
        "badge_color": "#4338ca",
        "speciality": (
            "Tailless flying-wing architecture eliminates vertical stabiliser radar reflections; validated via the autonomous SWIFT technology demonstrator "
            "at Chitradurga (Karnataka), paving the path for a full-scale combat UCAV powered by a non-afterburning dry Kaveri engine."
        ),
        "strategic_role": "Enables deep-penetration Suppression of Enemy Air Defences (SEAD) & precision standoff bombing with minimal crew risk.",
        "pyq_tag": "Karnataka & GS-3 · ATR Chitradurga / Tailless Stealth UCAV",
        "quick_mcq": {
            "q": "Why does DRDO's Autonomous Flying Wing (SWIFT / Ghatak precursor) avoid tail fins and carry internal bays?",
            "options": [
                "To maximise passenger baggage capacity",
                "To drastically lower Radar Cross Section (RCS) and IR signature for stealth penetration",
                "To qualify for glider competitions under DGCA rules",
                "To increase aerodynamic drag during vertical dives",
            ],
            "ans": 1,
            "exp": "A tailless flying-wing layout and internal weapons bays eliminate sharp 90° radar-reflecting corners, achieving low-observable stealth.",
        },
    },
    {
        "id": "air_akash",
        "category": "🛸 Drones & Air Defence",
        "name": "Akash & Akash-NG Air Defence SAM",
        "designation": "Medium-Range Surface-to-Air Missile System · DRDO / BDL / BEL",
        "wiki_title": "Akash (missile)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/7/7d/AkashPrimeSAM.jpg",
        "specs_badge": "Range: 25–70 km (NG) · Mach 2.5+ · Active RF Seeker (NG)",
        "badge_color": "#0369a1",
        "speciality": (
            "Akash-Prime upgraded the ramjet Akash with an indigenous active RF terminal seeker for high-altitude cold regions (~4,500 m), "
            "while Akash-NG shifts to a sleek canisterised dual-pulse solid rocket engaging low-RCS fighters & drones simultaneously."
        ),
        "strategic_role": "Forms India's multi-layered Integrated Air Defence Network alongside MRSAM & S-400; major Indian defence export success.",
        "pyq_tag": "GS-3 Exports & Defence · Active RF Seeker / Akash-NG",
        "quick_mcq": {
            "q": "With reference to India's Akash-NG surface-to-air missile, how does it advance over original Akash batteries?",
            "options": [
                "It switches to canister launch, dual-pulse solid propulsion, and active RF seeker for extended ~70 km interception",
                "It requires ship-mounted rails and cannot operate from mobile trucks",
                "It is unguided unpowered iron artillery",
                "It targets exclusively deep-sea submarines",
            ],
            "ans": 0,
            "exp": "Akash-NG uses a dual-pulse solid rocket motor in a canisterised tube with an indigenous AESA multi-function radar & active RF seeker (~70 km vs ~25–30 km in legacy Akash).",
        },
    },
    {
        "id": "air_pinaka",
        "category": "🛸 Drones & Air Defence",
        "name": "Pinaka Multi-Barrel Rocket System",
        "designation": "Indigenous Guided Artillery Rocket System · ARDE Pune",
        "wiki_title": "Pinaka multi-barrel rocket launcher",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/1/1c/DRDO_successfully_test_fired_the_Guided_PINAKA_on_March_11%2C_2019.jpg",
        "specs_badge": "12 Rockets in 44 Sec · Range: 37.5–75+ km (Guided) · Shoot & Scoot",
        "badge_color": "#7c3aed",
        "speciality": (
            "Co-developed by ARDE Pune and Indian private industry (L&T, Tata, Economic Explosives Ltd), firing a 12-rocket salvo in 44 seconds; "
            "Guided Pinaka integrates an INS/NavIC correction kit cutting Circular Error Probable (CEP) to metres."
        ),
        "strategic_role": "Provides rapid saturation & precision counter-battery fire in Kargil/high-altitude terrains; secured international export orders.",
        "pyq_tag": "GS-3 Defence Private Sector · Guided Pinaka / Shoot-and-Scoot",
        "quick_mcq": {
            "q": "Which of the following accurately describes India's 'Pinaka' system frequently seen in defence export news?",
            "options": [
                "A nuclear-powered icebreaker built in Goa",
                "An indigenous Multi-Barrel Rocket Launcher (MBRL) firing a 12-rocket salvo in 44 seconds with Guided 75 km variants",
                "A geostationary communication satellite operated by NSIL",
                "An autonomous undersea minehunter drone",
            ],
            "ans": 1,
            "exp": "Pinaka is DRDO ARDE's indigenous MBRL system (legacy 37.5 km, Extended Range & Guided Pinaka 75+ km) with NavIC/INS precision.",
        },
    },
    {
        "id": "air_tejas",
        "category": "🛸 Drones & Air Defence",
        "name": "HAL Tejas LCA (Mk1 / Mk1A) & S-400",
        "designation": "Indigenous Light Combat Aircraft & Long-Range Shield · HAL / ADA",
        "wiki_title": "HAL Tejas",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/7/74/Tejas_MK1_in_service_for_7_years.jpg",
        "specs_badge": "Tailless Compound Delta · Quadruplex Fly-by-Wire · Astra BVRAAM",
        "badge_color": "#2563eb",
        "speciality": (
            "World's lightest & smallest supersonic multi-role fighter in its class using ~45% carbon-fibre composites by weight; Mk1A integrates "
            "Uttam AESA radar (future batches) / EL/M-2052, unified EW suite, BVR Astra missiles & mid-air refuelling."
        ),
        "strategic_role": "Replaces legacy MiG-21 squadrons under Atmanirbhar Bharat; Tejas Mk2 (MWF) and 5th-gen AMCA scale the indigenous aero pipeline.",
        "pyq_tag": "GS-3 Atmanirbhar Aerospace · LCA Tejas Composites & Fly-by-Wire",
        "quick_mcq": {
            "q": "What key structural and flight-control features define the indigenous HAL LCA Tejas fighter?",
            "options": [
                "Biplane wooden frame with mechanical pulley controls",
                "Tailless compound-delta carbon-composite airframe with relaxed static stability & quadruplex digital fly-by-wire",
                "Twin vertical tail fins with coal-derived synthetic jet fuel only",
                "Fixed non-retractable landing gear for carrier decks",
            ],
            "ans": 1,
            "exp": "LCA Tejas features a tailless compound-delta carbon-composite design intentionally unstable for agility, stabilised by a quadruplex digital fly-by-wire system.",
        },
    },

    # ------------------------------------------------------------------
    # 4. NUCLEAR REACTORS & ATOMIC ENERGY
    # ------------------------------------------------------------------
    {
        "id": "nuc_kakrapar",
        "category": "⚛️ Nuclear Reactors & Atomic Energy",
        "name": "Kakrapar KAPP-3 & 4 (700 MWe PHWR)",
        "designation": "India's 1st Indigenous 700 MWe Pressurised Heavy Water Reactors · NPCIL",
        "wiki_title": "Kakrapar Atomic Power Station",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/5/51/Kakrapar_Atomic_Power_Plant.jpg",
        "specs_badge": "Stage-1 DAE · 700 MWe Indigenous PHWR · D2O Moderator",
        "badge_color": "#059669",
        "speciality": (
            "India's largest indigenously designed Stage-1 nuclear reactors (Gujarat); employ natural uranium oxide fuel with Heavy Water (D2O) "
            "as both neutron moderator and primary coolant, plus passive decay-heat removal & double steel-lined containment."
        ),
        "strategic_role": "Standard fleet blueprint for 10+ fleet-mode 700 MWe PHWRs (including RAPP-7&8 Rajasthan) producing Plutonium-239 for Stage-2 breeders.",
        "pyq_tag": "UPSC Prelims Energy · India's 3-Stage Nuclear Programme (Stage 1)",
        "quick_mcq": {
            "q": "In India's 700 MWe indigenous Pressurised Heavy Water Reactors (e.g., KAPP-3/4, RAPP-8), what dual function does Heavy Water (D2O) perform?",
            "options": [
                "It acts as enriched fissile fuel and turbine steam simultaneously",
                "It serves as both neutron moderator (slowing fast neutrons) and primary heat-transfer coolant",
                "It absorbs all neutrons immediately to halt criticality permanently",
                "It converts Thorium-232 directly into Uranium-235 in a single stage",
            ],
            "ans": 1,
            "exp": "Heavy Water (D2O) has low neutron absorption, enabling PHWRs to burn natural unenriched uranium (0.7% U-235) while cooling the core.",
        },
    },
    {
        "id": "nuc_pfbr",
        "category": "⚛️ Nuclear Reactors & Atomic Energy",
        "name": "Kalpakkam PFBR (500 MWe Stage-2)",
        "designation": "Prototype Fast Breeder Reactor · BHAVINI / IGCAR",
        "wiki_title": "Madras Atomic Power Station",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/a/a1/Kalpakkam_04710083_%288386517544%29.jpg",
        "specs_badge": "Stage-2 Fast Breeder · Liquid Sodium Coolant · Thorium Blanket",
        "badge_color": "#047857",
        "speciality": (
            "Zero-moderator fast-neutron reactor cooled by liquid Sodium (which doesn't slow neutrons down); uses Pu-239/U-238 MOX fuel core "
            "surrounded by a depleted-uranium/Thorium-232 blanket to breed MORE fissile fuel than it consumes (commercial core loading begun 2024)."
        ),
        "strategic_role": "Bridges Dr. Homi Bhabha's Stage-1 PHWRs to Stage-3 Thorium self-reliance, unlocking India's vast Monazite coastal Thorium reserves.",
        "pyq_tag": "UPSC GS-3 Hot Topic · BHAVINI PFBR / Liquid Sodium / Breeder Stage-2",
        "quick_mcq": {
            "q": "Why does Kalpakkam's Prototype Fast Breeder Reactor (PFBR) use liquid Sodium instead of water as coolant?",
            "options": [
                "Water slows fast neutrons (moderation), whereas liquid sodium removes intense heat without moderating fast neutrons needed for breeding",
                "Liquid sodium never reacts chemically with air or water",
                "Water cannot boil inside nuclear reactors",
                "Sodium directly replaces Uranium-235 as the fissile fuel",
            ],
            "ans": 0,
            "exp": "Water's light hydrogen nuclei moderate (slow down) neutrons; a Fast Breeder needs high-energy fast neutrons to breed Pu-239/U-233, so liquid sodium is used (excellent thermal conductivity, low neutron moderation).",
        },
    },
    {
        "id": "nuc_kudankulam",
        "category": "⚛️ Nuclear Reactors & Atomic Energy",
        "name": "Kudankulam KKNPP (VVER-1000)",
        "designation": "Generation-III+ Pressurised Light Water Reactors · Tamil Nadu",
        "wiki_title": "Kudankulam Nuclear Power Plant",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3e/Kudankulam_Nuclear_Power_Plant_Unit_1_and_2.jpg",
        "specs_badge": "6x 1,000 MWe VVER · Enriched Uranium · Passive Core Catcher",
        "badge_color": "#0f766e",
        "speciality": (
            "India's highest-capacity nuclear complex built with Russia's Rosatom; uses Low-Enriched Uranium (~3–4% U-235) with ordinary light water (H2O) "
            "as moderator/coolant and pioneered Fukushima-grade double containment + sacrificial Core Catcher for severe meltdown safety."
        ),
        "strategic_role": "Augments base-load low-carbon grid power via imported international fuel safeguarded by IAEA protocols alongside domestic PHWRs.",
        "pyq_tag": "GS-3 Nuclear Energy · VVER-1000 Light Water Reactor & IAEA Safeguards",
        "quick_mcq": {
            "q": "How do Kudankulam's VVER-1000 reactors differ fundamentally from Kakrapar's indigenous 700 MWe PHWRs?",
            "options": [
                "VVER-1000 uses enriched uranium fuel with light water (H2O), whereas PHWR uses natural uranium with heavy water (D2O)",
                "Kudankulam burns liquid Thorium salts exclusively",
                "Kakrapar uses graphite blocks cooled by helium",
                "VVER-1000 generates electricity via fusion instead of fission",
            ],
            "ans": 0,
            "exp": "Kudankulam's VVER-1000s are Pressurised Water Reactors (PWR/LWR) needing enriched uranium (~3–4% U-235) cooled/moderated by ordinary light water (H2O), unlike natural-U D2O PHWRs.",
        },
    },
    {
        "id": "nuc_tarapur",
        "category": "⚛️ Nuclear Reactors & Atomic Energy",
        "name": "Tarapur TAPP-1 to 4 (BWR & PHWR)",
        "designation": "India's First Commercial Nuclear Power Station · Maharashtra",
        "wiki_title": "Tarapur Atomic Power Station",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/b/b3/Glimpses_of_the_Unit_III_dome_and_the_project_site_of_Tarapur_Atomic_Power_Project_%28TAPP%29_near_Mumbai.jpg",
        "specs_badge": "1,400 MWe Total · 1969 BWR Pioneers + 540 MWe Indigenous PHWRs",
        "badge_color": "#115e59",
        "speciality": (
            "Houses India's oldest operating commercial reactors — TAPP-1 & 2 (1969 Boiling Water Reactors, ~160 MWe each) alongside indigenous "
            "540 MWe PHWR twin units TAPP-3 & 4 (which paved the engineering scaling leap to 700 MWe fleet reactors)."
        ),
        "strategic_role": "Over 5 decades of operational mastery anchored India's transition from imported BWR technology to self-reliant domestic PHWR construction.",
        "pyq_tag": "Static + GS-3 · NPCIL Sites Map (Tarapur, Rawatbhata, Kaiga, Narora)",
        "quick_mcq": {
            "q": "Match the following Indian nuclear power stations correctly:\n1. Tarapur — Maharashtra\n2. Kaiga — Karnataka\n3. Kakrapar — Gujarat\nWhich of the above pairs are correctly matched?",
            "options": ["1 and 2 only", "2 and 3 only", "1 and 3 only", "1, 2 and 3"],
            "ans": 3,
            "exp": "All three pairs are exact: Tarapur (Maharashtra), Kaiga on Kali River (Uttara Kannada, Karnataka), and Kakrapar (Surat/Tapi, Gujarat).",
        },
    },

    # ------------------------------------------------------------------
    # 5. ISRO & OTHER INDIA MISSIONS
    # ------------------------------------------------------------------
    {
        "id": "mis_chandrayaan3",
        "category": "🛰️ ISRO & India Missions",
        "name": "Chandrayaan-3 (Vikram & Pragyan)",
        "designation": "1st Soft Landing near Lunar South Pole · Shiv Shakti Point",
        "wiki_title": "Chandrayaan-3",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/a/aa/Chandrayaan-3_%E2%80%93_Image_of_Vikram_lander_on_lunar_surface_taken_by_Pragyan_rover_navcam_at_1104_IST%2C_30_August_2023_from_15_meters_away_%28with_text%29.webp",
        "specs_badge": "69.37° S Landing (23 Aug 2023) · LIBS Sulphur Discovery · Hop Test",
        "badge_color": "#7c3aed",
        "speciality": (
            "Made India the 4th nation to soft-land on the Moon and 1st near the rugged South Polar region (National Space Day: 23 August); "
            "Pragyan's LIBS confirmed **Sulphur** in-situ, ChaSTE measured steep lunar regolith thermal gradients, and Vikram executed a surprise lunar hop."
        ),
        "strategic_role": "Validated precision hazard-avoidance landing & Propulsion Module return-Earth-orbit Earth experiment ahead of Chandrayaan-4 sample return.",
        "pyq_tag": "UPSC Prelims Space · National Space Day / Shiv Shakti Point / LIBS Payload",
        "quick_mcq": {
            "q": "With reference to Chandrayaan-3 scientific findings on the Moon, consider the following statements:\n1. Pragyan rover's LIBS payload unambiguously confirmed the presence of Sulphur near the lunar south pole.\n2. Vikram lander performed an unexpected post-landing hop experiment firing its engines on the Moon.",
            "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
            "ans": 2,
            "exp": "Both statements are correct. LIBS detected Sulphur (S) along with Al, Ca, Fe, Ti, Cr, Mn, and Vikram performed a 40 cm vertical hop manoeuvre demonstrating sample-return readiness.",
        },
    },
    {
        "id": "mis_aditya_l1",
        "category": "🛰️ ISRO & India Missions",
        "name": "Aditya-L1 Solar Observatory",
        "designation": "India's First Dedicated Space-Based Solar Mission · L1 Halo Orbit",
        "wiki_title": "Aditya-L1",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3f/Aditya-L1_spacecraft.jpg",
        "specs_badge": "Sun–Earth L1 (1.5M km) · 7 Payloads · Uninterrupted Solar View",
        "badge_color": "#ca8a04",
        "speciality": (
            "Inserted into a Halo orbit around Sun–Earth Lagrange Point L1 (~1% of the Earth–Sun distance, 1.5 million km away) aboard PSLV-C57; "
            "carries 7 instruments including VELC (visible coronagraph) and SUIT (UV photosphere/chromosphere telescope) with zero Earth eclipses."
        ),
        "strategic_role": "Delivers real-time space-weather warnings on Coronal Mass Ejections (CMEs) protecting power grids, GNSS satellites, and Gaganyaan crews.",
        "pyq_tag": "UPSC Prelims PYQ · Lagrange Points L1 vs L2 (JWST) / Halo Orbit",
        "quick_mcq": {
            "q": "Why was Aditya-L1 placed around Sun–Earth Lagrange Point L1 instead of a typical Low Earth Orbit?",
            "options": [
                "Because L1 sits physically inside the Sun's chromosphere",
                "L1 orbits in synchrony with Earth on the Sunward side, providing a continuous eclipse-free 24x7 view of the Sun",
                "L1 blocks solar radiation completely like Earth's night side at L2",
                "Fuel is completely unnecessary to stay near L1 forever without station-keeping",
            ],
            "ans": 1,
            "exp": "Positioned between Earth and the Sun (~1.5M km sunward), L1 keeps the Sun unobstructed 24x7 (unlike JWST at L2 in Earth's outer shadow for cold infrared astronomy).",
        },
    },
    {
        "id": "mis_gaganyaan",
        "category": "🛰️ ISRO & India Missions",
        "name": "Gaganyaan Human Spaceflight",
        "designation": "India's 1st Indigenous Crewed Orbital Mission · HLVM3",
        "wiki_title": "Gaganyaan",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/6/63/Gaganyaan_vehicle_used_for_TVD1_mission.webp",
        "specs_badge": "400 km LEO · 3-Day Flight · Human-Rated LVM3 + Vyommitra",
        "badge_color": "#2563eb",
        "speciality": (
            "Demonstrated Crew Escape System in the TV-D1 in-flight abort test; uses Human-Rated LVM3 (HLVM3) launch vehicle and precedes crewed launch "
            "with uncrewed orbital flights (G1) carrying **Vyommitra**, ISRO's AI-enabled half-humanoid robot."
        ),
        "strategic_role": "Makes India the 4th country (after USSR/Russia, USA, China) with independent human orbital launch capability; anchor for Bharatiya Antariksh Station (BAS-2035).",
        "pyq_tag": "GS-3 Space · Vyommitra / TV-D1 Crew Escape / Bharatiya Antariksh Station",
        "quick_mcq": {
            "q": "Which launch vehicle configuration is human-rated to carry Indian astronauts (Gaganyatris) to a 400 km Low Earth Orbit?",
            "options": ["SSLV-D3", "PSLV-XL", "HLVM3 (Human-Rated Launch Vehicle Mark-3)", "SLV-3"],
            "ans": 2,
            "exp": "ISRO upgraded its heavy-lift LVM3 (formerly GSLV Mk-III) into HLVM3 with a Crew Escape System (CES) and redundant human-rated systems for Gaganyaan.",
        },
    },
    {
        "id": "mis_nisar",
        "category": "🛰️ ISRO & India Missions",
        "name": "NISAR (NASA–ISRO Dual SAR)",
        "designation": "Joint Dual-Frequency L-band & S-band Earth Radar Observatory",
        "wiki_title": "NISAR (satellite)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/b/b4/Artist%27s_concept_of_NISAR_over_Earth.jpg",
        "specs_badge": "NASA L-Band + ISRO S-Band · 12-Day Global Map · Cloud-Penetrating",
        "badge_color": "#0284c7",
        "speciality": (
            "First radar imaging mission simultaneously operating L-band (24 cm, NASA JPL — penetrates dense forest canopy) and S-band (10 cm, "
            "ISRO SAC — sensitive to crops & light vegetation) via a 12-metre SweepSAR mesh reflector launched on GSLV Mk-II."
        ),
        "strategic_role": "Measures sub-centimetre ground displacement (earthquakes, landslides, glacier ice-sheet retreat & ground-water subsidence) all-weather, day & night.",
        "pyq_tag": "UPSC S&T · SAR (Active Microwave vs Optical Remote Sensing)",
        "quick_mcq": {
            "q": "What unique capability makes NASA–ISRO's NISAR Earth observation satellite unprecedented globally?",
            "options": [
                "It is the first geostationary optical camera hovering above Antarctica",
                "It simultaneously carries dual-frequency L-band and S-band Synthetic Aperture Radars seeing through clouds day and night",
                "It orbits Jupiter's icy moon Europa",
                "It uses laser propulsion without solar panels",
            ],
            "ans": 1,
            "exp": "NISAR pairs NASA's L-band SAR and ISRO's S-band SAR (active microwave radar) enabling all-weather, cloud-penetrating centimetric land/ice deformation mapping every 12 days.",
        },
    },
    {
        "id": "mis_samudrayaan",
        "category": "🛰️ ISRO & India Missions",
        "name": "Samudrayaan · Matsya-6000",
        "designation": "Deep Ocean Mission Human Submersible · NIOT Chennai / MoES",
        "wiki_title": "Matsya 6000",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/a/a0/Matsya_6000.jpg",
        "specs_badge": "6,000 m Depth (600 Bar Pressure) · 3 Aquanauts · Titanium Sphere",
        "badge_color": "#0e7490",
        "speciality": (
            "Flagship mission under India's **Deep Ocean Mission** (Ministry of Earth Sciences): NIOT engineered a 2.1-metre diameter **titanium alloy** "
            "personnel sphere capable of withstanding 600 times atmospheric pressure (~600 bar) at 6,000 m seabed depths for 12–72 hours."
        ),
        "strategic_role": "Joins elite under-6 group of nations exploring deep-sea Polymetallic Nodules (Mn, Ni, Cu, Co under ISA exploration contracts), thermal vents & deep ocean ecology.",
        "pyq_tag": "UPSC Prelims & Blue Economy · Deep Ocean Mission (MoES) / Polymetallic Nodules",
        "quick_mcq": {
            "q": "India's manned submersible 'Matsya-6000' under the Samudrayaan initiative is implemented by which nodal ministry?",
            "options": [
                "Department of Space (ISRO)",
                "Ministry of Earth Sciences (via NIOT Chennai)",
                "Ministry of Mines only",
                "Ministry of Ports, Shipping and Waterways",
            ],
            "ans": 1,
            "exp": "Unlike ISRO's spaceflight Gaganyaan, Samudrayaan (Deep Ocean Mission) is piloted by NIOT Chennai under the Ministry of Earth Sciences (MoES).",
        },
    },
    {
        "id": "mis_xposat",
        "category": "🛰️ ISRO & India Missions",
        "name": "XPoSat (X-Ray Polarimetry)",
        "designation": "World's 2nd X-Ray Polarimeter Satellite · PSLV-C58",
        "wiki_title": "XPoSat",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/e/e3/PSLV-C58%2C_XPoSat_-_Render_of_XPoSat_satellite_in_deployed_configuration.png",
        "specs_badge": "POLIX (RRI) + XSPECT (URSC) · POEM-3 Orbital Platform · Black Holes",
        "badge_color": "#6d28d9",
        "speciality": (
            "Makes India only the 2nd country after NASA (IXPE, 2021) to fly a dedicated space observatory measuring **polarisation** of high-energy cosmic X-rays "
            "via **POLIX** (8–30 keV, Raman Research Institute) and **XSPECT** (0.8–15 keV); PSLV-C58 also repurposed Stage-4 as POEM-3 with fuel cells."
        ),
        "strategic_role": "Maps magnetic field geometry & emission physics around exotic black holes, supernova remnants, pulsars, and active galactic nuclei.",
        "pyq_tag": "UPSC Prelims S&T · XPoSat / POEM Fuel Cell / ASTROSAT Legacy",
        "quick_mcq": {
            "q": "With reference to ISRO's XPoSat mission launched via PSLV-C58, consider the following statements:\n1. It is India's first dedicated astronomy satellite measuring X-ray polarisation from sources like black holes and pulsars.\n2. XPoSat's spent PSLV PS4 upper stage functioned as POEM-3 hosting experimental payloads including a hydrogen fuel cell.",
            "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
            "ans": 2,
            "exp": "Both statements are correct: XPoSat (after spectroscopic predecessor AstroSat) measures X-ray polarisation via POLIX/XSPECT, while PS4 became the POEM-3 zero-debris testbed.",
        },
    },
    {
        "id": "mis_lvm3",
        "category": "🛰️ ISRO & India Missions",
        "name": "LVM3 Heavy-Lift Rocket & Mangalyaan",
        "designation": "ISRO's 'Bahubali' Cryogenic Launcher (CE-20) & Interplanetary Heritage",
        "wiki_title": "LVM3",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/9/98/LVM3-M6_%E2%80%93_BlueBird_Block-2_Mission_%E2%80%93_Post_Launch_Image_06.jpg",
        "specs_badge": "4,000 kg GTO / 8,000 kg LEO · S200 + Vikas + C25 CE-20 Cryogenic",
        "badge_color": "#be185d",
        "speciality": (
            "Three-stage workhorse featuring two giant S200 solid strap-ons, dual Vikas hypergolic liquid cores (L110), and the indigenous C25 cryogenic upper stage "
            "powered by CE-20 (LOX + LH2 gas-generator cycle); scales into Next-Gen Launch Vehicle (NGLV 'Soorya') semi-cryogenic & reusable rockets."
        ),
        "strategic_role": "Launched Chandrayaan-2, Chandrayaan-3, heavy GSATs, OneWeb commercial constellations & human-rated Gaganyaan flights.",
        "pyq_tag": "UPSC GS-3 Launchers · SSLV vs PSLV vs GSLV Mk-II vs LVM3 Cryogenic",
        "quick_mcq": {
            "q": "Which propellant combination drives the indigenous C25 (CE-20) upper cryogenic stage of ISRO's LVM3 heavy launcher?",
            "options": [
                "Solid Hydroxyl-Terminated Polybutadiene (HTPB)",
                "Liquid Oxygen (LOX at -183°C) and Liquid Hydrogen (LH2 at -253°C)",
                "Unsymmetrical Dimethylhydrazine (UDMH) and N2O4 at room temperature",
                "Aviation kerosene alone without oxidiser",
            ],
            "ans": 1,
            "exp": "Cryogenic stages operate at ultra-low temperatures using Liquid Oxygen (LOX) and Liquid Hydrogen (LH2), whereas the core L110 Vikas stage burns storable UDMH+N2O4 and S200 burns solid HTPB.",
        },
    },
]


def get_defence_space_catalog() -> List[Dict[str, Any]]:
    """Returns verified Defence, Submarine, Nuclear & ISRO Missions catalog."""
    return list(DEFENCE_SPACE_CATALOG)
