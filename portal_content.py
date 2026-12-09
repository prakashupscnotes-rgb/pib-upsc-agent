"""
You to UPSC Portal Content Engine:
Official educational knowledge base reflecting user's YouTube channel '@youtoupsc'
and handwritten KEA & UPSC exam framework (Static 8-10 Q + Dynamic 20-25 Q).
"""

# Channel Branding Details
CHANNEL_NAME = "You to Upsc"
CHANNEL_HANDLE = "@youtoupsc"
CHANNEL_TAGLINE = "From Aspiration to Action"
CHANNEL_URL = "https://www.youtube.com/@youtoupsc"

# STATIC CORNER [8-10 Questions Weightage in KEA & UPSC]
STATIC_MODULES = {
    "karnataka_budget": {
        "title": "Karnataka State Budget 2026-27 Core Benchmarks",
        "weightage": "High Yield (KEA 4-5 Questions)",
        "pointers": [
            "• Total Budget Outlay: Estimated at over ₹3.71 Lakh Crore, focusing on human capital and regional infrastructure.",
            "• GSDP Growth: Karnataka GSDP projected to expand at 7.5% - 8.2%, driven by services and high-tech manufacturing.",
            "• Fiscal Prudence: Fiscal deficit pegged within the 3.0% limit stipulated by the Karnataka Fiscal Responsibility Act (KFRA).",
            "• Sectoral Thrust: Heavy outlays for Bengaluru suburban rail, irrigation networks in Upper Krishna & Kalasa-Banduri projects.",
            "• Kalyana Karnataka (Article 371-J): Special development allocation of ₹5,000 Crore administered through KKRDB."
        ]
    },
    "karnataka_economic_survey": {
        "title": "Karnataka Economic Survey Key Findings",
        "weightage": "High Yield (KEA 3-4 Questions)",
        "pointers": [
            "• Tertiary Sector Leadership: Services sector accounts for over 64% of Karnataka's Gross State Value Added (GSVA).",
            "• IT & Biotechnology Hub: Karnataka contributes over 40% of India's total software and electronic service exports.",
            "• Agriculture & Allied: Primary sector employs ~42% of workforce; agro-climatic zones range from coastal to northern dry zones.",
            "• Forest Cover: Western Ghats corridor represents one of the world's eight 'hottest hotspots' of biological diversity.",
            "• Renewable Energy Benchmark: Karnataka ranks among India's top states in installed solar (Pavagada Solar Park) and wind capacity."
        ]
    },
    "karnataka_schemes": {
        "title": "Karnataka Core State Welfare Schemes (Guarantee Framework)",
        "weightage": "High Yield (KEA 4-6 Questions)",
        "pointers": [
            "• Gruha Lakshmi: Direct benefit transfer (DBT) of ₹2,000 per month to women heads of eligible households.",
            "• Yuva Nidhi: Unemployment assistance of ₹3,000/month for degree holders and ₹1,500/month for diploma holders (up to 2 years).",
            "• Shakti Scheme: Free bus transportation for women and transgenders in non-premium KSRTC, BMTC, NWKRTC, and KKRTC buses.",
            "• Anna Bhagya: Supply of 10 kg of food grains per person per month to BPL and Antyodaya cardholders (DBT cash component for 5 kg).",
            "• Gruha Jyothi: Up to 200 units of free domestic electricity per month for registered residential households."
        ]
    },
    "central_schemes": {
        "title": "Central Government Flagship Schemes in News",
        "weightage": "High Yield (UPSC & KEA)",
        "pointers": [
            "• SVAMITVA Scheme: Nodal Ministry: Panchayati Raj. Drone-based survey to issue digitized Property Cards in rural Abadi lands.",
            "• WDC-PMKSY 2.0: Watershed Development Component under Ministry of Rural Development; achieved 89% financial utilization benchmark.",
            "• Dr. Ambedkar Medical Aid Scheme: Up to ₹3.50 Lakh financial assistance for SC/ST patients suffering from life-threatening ailments.",
            "• PM-KISAN: Income support of ₹6,000/year in three equal installments to all landholding farmer families via Aadhaar-seeded bank accounts."
        ]
    }
}

# ACCURATE SPECIES & WILDLIFE IN NEWS (Verified Local Wildlife Photography & Official IUCN Tags)
SPECIES_IN_NEWS = [
    {
        "id": "species_bengal_tiger",
        "name": "Bengal Tiger (Panthera tigris)",
        "scientific_name": "Panthera tigris tigris",
        "wiki_title": "Bengal tiger",
        "biome": "Western Ghats",
        "is_karnataka": True,
        "pyq_tag": "UPSC Prelims 2020 · Critical Tiger Habitats & Bandipur",
        "protected_areas": "Bandipur TR, Nagarahole TR, BRT TR, Kali TR (Karnataka)",
        "image_url": "static/species/bengal_tiger.jpg",
        "iucn_status": "Endangered",
        "iucn_badge_color": "#dc2626",
        "wpa_schedule": "Schedule I (Highest Protection)",
        "cites": "Appendix I",
        "karnataka_link": "Karnataka is one of India's premier tiger states with 563+ tigers across Bandipur, Nagarahole, BRT, Bhadra, and Kali Tiger Reserves.",
        "why_in_news": "Celebration of 50+ years of Project Tiger, NTCA national corridor census, and AI-enabled thermal anti-poaching camera surveillance in Bandipur.",
        "quick_mcq": {
            "q": "Which of the following protected areas in Karnataka hosts BOTH Tiger Reserve status AND forms part of the Nilgiri Biosphere Reserve?\n1. Bandipur\n2. Nagarahole\n3. Kali Tiger Reserve",
            "options": ["A) 1 and 2 only", "B) 2 and 3 only", "C) 1 only", "D) 1, 2 and 3"],
            "ans": 0,
            "exp": "Bandipur and Nagarahole lie inside the Nilgiri Biosphere Reserve (tri-junction of Karnataka, Kerala, TN). Kali Tiger Reserve (Dandeli-Anshi) is in Uttara Kannada (Northern Western Ghats)."
        }
    },
    {
        "id": "species_gangetic_dolphin",
        "name": "Gangetic River Dolphin (Platanista gangetica)",
        "scientific_name": "Platanista gangetica",
        "wiki_title": "South Asian river dolphin",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2015 / 2020 · National Aquatic Animal",
        "protected_areas": "Vikramshila Dolphin Sanctuary, Upper Ganga Ramsar, Kaziranga",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Susu_or_Ganges_River_Dolphin_%28Platanista_gangetica%29.jpg",
        "iucn_status": "Endangered",
        "iucn_badge_color": "#dc2626",
        "wpa_schedule": "Schedule I (National Aquatic Animal)",
        "cites": "Appendix I",
        "karnataka_link": "Freshwater apex bio-indicator spanning the Ganga–Brahmaputra–Meghna river systems across Uttar Pradesh, Bihar (Vikramshila), Assam, and West Bengal.",
        "why_in_news": "India's National Project Dolphin uses passive acoustic hydrophone monitoring to track echolocation clicks and mitigate river vessel acoustic noise & siltation.",
        "quick_mcq": {
            "q": "With reference to the Gangetic River Dolphin (Platanista gangetica), consider:\n1. It is functionally blind and hunts using ultrasonic echolocation.\n2. It is protected under Schedule I of the Wildlife (Protection) Act, 1972.\n3. It inhabits coastal marine estuaries along the Konkan coast.",
            "options": ["A) 1 and 2 only", "B) 2 and 3 only", "C) 1 only", "D) 1, 2 and 3"],
            "ans": 0,
            "exp": "Statements 1 & 2 are correct. Statement 3 is incorrect: it is an obligate freshwater cetacean of the Ganga-Brahmaputra-Meghna system, not marine Konkan waters."
        }
    },
    {
        "id": "species_snow_leopard",
        "name": "Snow Leopard (Panthera uncia)",
        "scientific_name": "Panthera uncia",
        "wiki_title": "Snow leopard",
        "biome": "Himalayan",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2024 · WII SPAI Census & SECURE Himalaya",
        "protected_areas": "Hemis NP (Ladakh), Kibber WLS (HP), Gangotri NP, Khangchendzonga",
        "image_url": "static/species/snow_leopard.jpg",
        "iucn_status": "Vulnerable",
        "iucn_badge_color": "#ea580c",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "High-altitude mountain indicator species found across Ladakh, Himachal Pradesh, Uttarakhand, Sikkim, and Arunachal Pradesh.",
        "why_in_news": "First-ever systematic Snow Leopard Population Assessment in India (SPAI) conducted by Wildlife Institute of India (WII), confirming 718 individuals in India.",
        "quick_mcq": {
            "q": "According to WII's Snow Leopard Population Assessment in India (SPAI), which State / UT recorded the highest Snow Leopard population?",
            "options": ["A) Sikkim", "B) Ladakh", "C) Uttarakhand", "D) Arunachal Pradesh"],
            "ans": 1,
            "exp": "Ladakh recorded 477 snow leopards — nearly two-thirds of India's total 718 individuals surveyed across high Himalayan states/UTs."
        }
    },
    {
        "id": "species_hornbill",
        "name": "Great Indian Hornbill (Buceros bicornis)",
        "scientific_name": "Buceros bicornis",
        "wiki_title": "Great hornbill",
        "biome": "Western Ghats",
        "is_karnataka": True,
        "pyq_tag": "UPSC Prelims 2016 · Naturally Found in India & Western Ghats",
        "protected_areas": "Kali TR / Dandeli, Anshi, Pakke TR (Arunachal), Anamalai",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/b/b7/Great_hornbill_male_at_Thattekad.jpg",
        "iucn_status": "Vulnerable",
        "iucn_badge_color": "#ea580c",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Keystone tropical rainforest seed disperser across Kali Tiger Reserve (Dandeli), Anshi, Kudremukh (Western Ghats) and Pakke Tiger Reserve (Arunachal).",
        "why_in_news": "Community-led Hornbill Nest Adoption Programme (HNAP) showcased as a premier grassroots conservation model for Western Ghats and Northeast canopy corridors.",
        "quick_mcq": {
            "q": "Why is the Great Indian Hornbill ecologically termed a 'Farmer of the Forest' across the Western Ghats and Pakke?",
            "options": [
                "A) It digs alluvial burrows to aerate paddy soils",
                "B) It disperses large-seeded rainforest trees (wild figs, nutmegs) over wide canopy ranges",
                "C) It pollinates alpine rhododendrons at 4,000 m",
                "D) It acts exclusively as a grassland granivore"
            ],
            "ans": 1,
            "exp": "Great Hornbills consume nutrient-rich drupes and figs whole and disperse viable large forest seeds kilometres away intact (Karnataka Dandeli & Pakke TR)."
        }
    },
    {
        "id": "species_king_cobra",
        "name": "King Cobra (Ophiophagus hannah)",
        "scientific_name": "Ophiophagus hannah",
        "wiki_title": "King cobra",
        "biome": "Western Ghats",
        "is_karnataka": True,
        "pyq_tag": "KEA / KPSC Science & Ecology · Agumbe Rainforest Sanctuary",
        "protected_areas": "Someshwara WLS, Agumbe (Shivamogga), Kudremukh NP",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/4/4d/12_-_The_Mystical_King_Cobra_and_Coffee_Forests.jpg",
        "iucn_status": "Vulnerable",
        "iucn_badge_color": "#ea580c",
        "wpa_schedule": "Schedule II",
        "cites": "Appendix II",
        "karnataka_link": "Agumbe Rainforest Research Station (Shivamogga, Karnataka) is India's pioneering telemetry study hub for Western Ghats King Cobras.",
        "why_in_news": "Taxonomic reassessment identifying distinct Western Ghats lineage populations and emphasizing Agumbe shola leaf-litter nest conservation.",
        "quick_mcq": {
            "q": "Which distinct biological trait sets King Cobra (Ophiophagus hannah) apart from almost all other snake species globally?",
            "options": [
                "A) Exclusively herbivorous juvenile diet",
                "B) Females construct and guard elevated leaf-litter nests to incubate eggs",
                "C) Strictly nocturnal hibernation inside desert burrows",
                "D) Complete absence of neurotoxic venom"
            ],
            "ans": 1,
            "exp": "Female King Cobras uniquely gather bamboo and rainforest leaf litter into mound nests (monitored in Agumbe, Shivamogga) and guard eggs until hatching."
        }
    },
    {
        "id": "species_asian_elephant",
        "name": "Asian Elephant (Elephas maximus)",
        "scientific_name": "Elephas maximus indicus",
        "wiki_title": "Asian elephant",
        "biome": "Western Ghats",
        "is_karnataka": True,
        "pyq_tag": "UPSC Prelims 2020 · Indian Elephant Corridors & State Share",
        "protected_areas": "Mysore Elephant Reserve, Nagarahole, Bandipur, Bannerghatta",
        "image_url": "static/species/asian_elephant.jpg",
        "iucn_status": "Endangered",
        "iucn_badge_color": "#dc2626",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Karnataka hosts India's highest elephant population (~6,395 wild elephants). Key habitat includes Mysore Elephant Reserve and Nilgiri Biosphere Reserve.",
        "why_in_news": "Notification of interstate jumbo movement corridors connecting Karnataka, Kerala, and Tamil Nadu; railway sensor deployment to curb elephant-train collisions.",
        "quick_mcq": {
            "q": "Which Indian state consistently hosts the single largest wild Asian Elephant population and serves as anchor for the Nilgiri–Eastern Ghats corridor?",
            "options": ["A) Madhya Pradesh", "B) Karnataka", "C) Gujarat", "D) Himachal Pradesh"],
            "ans": 1,
            "exp": "Karnataka (~6,395 elephants) holds India's highest state elephant population, anchored by Bandipur, Nagarahole, BRT, and Bannerghatta."
        }
    },
    {
        "id": "species_olive_ridley",
        "name": "Olive Ridley Sea Turtle (Lepidochelys olivacea)",
        "scientific_name": "Lepidochelys olivacea",
        "wiki_title": "Olive ridley sea turtle",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": True,
        "pyq_tag": "UPSC Prelims 2022 · Gahirmatha & Coast Guard Operation Olivia",
        "protected_areas": "Gahirmatha Marine WLS (Bhitarkanika), Rushikulya, Karwar/Udupi Coast",
        "image_url": "static/species/olive_ridley.jpg",
        "iucn_status": "Vulnerable",
        "iucn_badge_color": "#ea580c",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Occasional nesting observed along the Uttara Kannada and Udupi coastlines; major mass nesting (Arribada) occurs at Gahirmatha and Rushikulya in Odisha.",
        "why_in_news": "Indian Coast Guard initiates annual 'Operation Olivia' with interceptor boats and TED (Turtle Excluder Devices) to protect synchronized mass nesting.",
        "quick_mcq": {
            "q": "'Operation Olivia', conducted annually by the Indian Coast Guard, primarily safeguards:",
            "options": [
                "A) Snow Leopards in Ladakh glaciers",
                "B) Mass Arribada nesting of Olive Ridley Sea Turtles along Odisha's coast",
                "C) Mangrove afforestation along Rann of Kutch",
                "D) Great Indian Bustards in Thar grasslands"
            ],
            "ans": 1,
            "exp": "Operation Olivia patrols Odisha coasts (Gahirmatha / Bhitarkanika & Rushikulya) enforcing Turtle Excluder Devices (TEDs) during Olive Ridley nesting."
        }
    },
    {
        "id": "species_great_indian_bustard",
        "name": "Great Indian Bustard (Ardeotis nigriceps)",
        "scientific_name": "Ardeotis nigriceps",
        "wiki_title": "Great Indian bustard",
        "biome": "Grasslands & Desert",
        "is_karnataka": True,
        "pyq_tag": "UPSC Prelims 2020 · Desert NP & Supreme Court Power Line Order",
        "protected_areas": "Desert NP (Rajasthan), Naliya (Gujarat), Ranebennur / Siruguppa (Karnataka historic)",
        "image_url": "static/species/great_indian_bustard.jpg",
        "iucn_status": "Critically Endangered",
        "iucn_badge_color": "#991b1b",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Flagship grassland bird species; historically reported in Ranebennur Blackbuck Sanctuary and Bellary grasslands; current stronghold in Desert NP, Rajasthan.",
        "why_in_news": "Supreme Court appointed expert committee on undergrounding high-voltage power transmission cables to prevent fatal bird collisions.",
        "quick_mcq": {
            "q": "What is the IUCN Red List conservation status of the Great Indian Bustard (Ardeotis nigriceps) and primary cause of adult mortality cited by SC?",
            "options": [
                "A) Least Concern · River dam siltation",
                "B) Critically Endangered · Collisions with overhead high-voltage transmission lines",
                "C) Near Threatened · Bottom trawling nets",
                "D) Vulnerable · Bamboo flowering cycles"
            ],
            "ans": 1,
            "exp": "Ardeotis nigriceps is Critically Endangered under IUCN (Schedule I, WPA 1972); poor frontal vision causes fatal strikes with overhead renewable power lines."
        }
    },
    {
        "id": "species_nilgiri_tahr",
        "name": "Nilgiri Tahr (Nilgiritragus hylocrius)",
        "scientific_name": "Nilgiritragus hylocrius",
        "wiki_title": "Nilgiri tahr",
        "biome": "Western Ghats",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Eravikulam Shola-Grasslands & Endemic Ungulates",
        "protected_areas": "Eravikulam NP (Kerala), Mukurthi NP, Anamalai TR (Tamil Nadu)",
        "image_url": "static/species/nilgiri_tahr.jpg",
        "iucn_status": "Endangered",
        "iucn_badge_color": "#dc2626",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Endemic ungulate of the southern Western Ghats montane grasslands (Shola ecosystem) across Tamil Nadu and Kerala borders.",
        "why_in_news": "Government of Tamil Nadu Project Nilgiri Tahr radio-collaring initiative to study seasonal elevation migration and reproductive cycles.",
        "quick_mcq": {
            "q": "Nilgiri Tahr is naturally endemic to which specialized Indian ecological zone?",
            "options": [
                "A) Tropical Shola–grassland cliffs of the Southern Western Ghats",
                "B) Saline mangrove swamps of Sundarbans",
                "C) Alpine cold desert plains of Ladakh",
                "D) Flooded Phumdi grasslands of Manipur"
            ],
            "ans": 0,
            "exp": "Nilgiri Tahr inhabits steep montane Shola-grassland escarpments (~1,200–2,600 m) of Kerala & Tamil Nadu, anchored by Eravikulam & Mukurthi NPs."
        }
    },
    {
        "id": "species_indian_rhino",
        "name": "Greater One-Horned Rhinoceros (Rhinoceros unicornis)",
        "scientific_name": "Rhinoceros unicornis",
        "wiki_title": "Indian rhinoceros",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Kaziranga Floodplain & IRV-2020",
        "protected_areas": "Kaziranga NP, Pobitora WLS, Manas NP (Assam), Jaldapara (WB), Dudhwa (UP)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/f/fb/Greater_one-horned_rhinoceros_%28Rhinoceros_unicornis%29_Kaziranga.jpg",
        "iucn_status": "Vulnerable",
        "iucn_badge_color": "#d97706",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Flagship tall alluvial floodplain grazer under Indian Rhino Vision (Kaziranga & Deepor Beel Brahmaputra belt).",
        "why_in_news": "Kaziranga & Assam translocation success (Indian Rhino Vision) and Brahmaputra flood highland corridor monitoring.",
        "quick_mcq": {
            "q": "Which Protected Area holds the single highest density & overall population of the Greater One-Horned Rhinoceros in India?",
            "options": [
                "A) Kaziranga National Park (and Pobitora WLS), Assam",
                "B) Keibul Lamjao National Park, Manipur",
                "C) Desert National Park, Rajasthan",
                "D) Gulf of Mannar Marine NP, Tamil Nadu"
            ],
            "ans": 0,
            "exp": "Kaziranga NP holds the world's largest Greater One-Horned Rhino population (~2,600+), while Pobitora WLS has the highest ecological density."
        }
    },
    {
        "id": "species_sangai_deer",
        "name": "Sangai Brow-Antlered Deer (Rucervus eldii)",
        "scientific_name": "Rucervus eldii",
        "wiki_title": "Eld's deer",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Phumdis of Loktak Lake & State Animal of Manipur",
        "protected_areas": "Keibul Lamjao National Park, Loktak Lake (Bishnupur, Manipur)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/0/07/Eld%27s_deer_or_thamin_%28Panolia_eldii_eldii%29_stag.jpg",
        "iucn_status": "Endangered",
        "iucn_badge_color": "#dc2626",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Manipur State Animal ('Dancing Deer') endemic exclusively to buoyant organic Phumdi islands of Loktak Lake.",
        "why_in_news": "Wetland hydrology & Montreux Record conservation efforts for Phumdi thickness in Keibul Lamjao National Park.",
        "quick_mcq": {
            "q": "The Endangered Sangai ('Dancing Deer') survives naturally only upon floating biomass 'Phumdis' inside:",
            "options": [
                "A) Keibul Lamjao National Park on Loktak Lake, Manipur",
                "B) Chilika Lagoon, Odisha",
                "C) Bhitarkanika Mangroves, Odisha",
                "D) Dachigam National Park, J&K"
            ],
            "ans": 0,
            "exp": "Keibul Lamjao on Loktak Lake (Manipur, Montreux Record site) is the world's only floating National Park and natural Sangai refuge."
        }
    },
    {
        "id": "species_irrawaddy_dolphin",
        "name": "Irrawaddy Dolphin (Orcaella brevirostris)",
        "scientific_name": "Orcaella brevirostris",
        "wiki_title": "Irrawaddy dolphin",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Chilika Brackish Lagoon & Riverine Cetaceans",
        "protected_areas": "Chilika Lagoon (Odisha), Bhitarkanika & Sundarbans estuaries",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/2/23/Irrawaddy_dolphin_1.jpg",
        "iucn_status": "Endangered",
        "iucn_badge_color": "#dc2626",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Euryhaline oceanic-brackish dolphin inhabiting Chilika Lagoon alongside freshwater Gangetic dolphin conservation under Project Dolphin.",
        "why_in_news": "Annual Chilika Lagoon cetacean census recording healthy calf recruitment and Montreux Record recovery.",
        "quick_mcq": {
            "q": "Unlike the strictly freshwater Gangetic Susu, the Endangered Irrawaddy Dolphin thrives primarily in brackish coastal lagoons such as:",
            "options": [
                "A) Wular Lake (J&K)",
                "B) Chilika Lake (Odisha)",
                "C) Sambhar Salt Lake (Rajasthan)",
                "D) Tso Kar (Ladakh)"
            ],
            "ans": 1,
            "exp": "Chilika Lagoon in Odisha supports the largest lagoon population of Irrawaddy dolphins in the world after natural sea-mouth restoration."
        }
    },
    {
        "id": "species_smooth_otter",
        "name": "Smooth-Coated Otter (Lutrogale perspicillata)",
        "scientific_name": "Lutrogale perspicillata",
        "wiki_title": "Smooth-coated otter",
        "biome": "Western Ghats",
        "is_karnataka": True,
        "pyq_tag": "KEA / UPSC Prelims · Tungabhadra Otter Reserve & Cauvery Ramsar",
        "protected_areas": "Tungabhadra Otter Conservation Reserve (Ballari/Vijayanagara), Kabini & Ranganathittu (Karnataka)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/1/14/Smooth-coated_otter_Lutrogale_perspicillata_Kabini.jpg",
        "iucn_status": "Vulnerable",
        "iucn_badge_color": "#d97706",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Karnataka hosts India's FIRST exclusive Otter Reserve — the 34 km Tungabhadra Otter Conservation Reserve — plus thriving packs along Kabini & Ranganathittu.",
        "why_in_news": "Sand-mining & riverine corridor protection in Karnataka's Tungabhadra and Cauvery–Ranganathittu Ramsar stretches.",
        "quick_mcq": {
            "q": "India's FIRST dedicated Otter Conservation Reserve was notified in Karnataka along a 34-km stretch of which river?",
            "options": [
                "A) Tungabhadra River (Hampi–Mudlapura belt)",
                "B) Narmada River (Jabalpur belt)",
                "C) Luni River (Barmer belt)",
                "D) Sutlej River (Harike belt)"
            ],
            "ans": 0,
            "exp": "Karnataka declared the 34-km Tungabhadra Otter Conservation Reserve near Hampi (Vijayanagara/Ballari) to safeguard Smooth-coated & Small-clawed otters."
        }
    },
    {
        "id": "species_saltwater_crocodile",
        "name": "Saltwater Crocodile (Crocodylus porosus)",
        "scientific_name": "Crocodylus porosus",
        "wiki_title": "Saltwater crocodile",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Bhitarkanika Mangroves & Project Crocodile 1975",
        "protected_areas": "Bhitarkanika NP (Odisha), Sundarbans (WB), Andaman & Nicobar Islands",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/35/Saltwater_crocodile_Bhitarkanika.jpg",
        "iucn_status": "Least Concern",
        "iucn_badge_color": "#059669",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I/II",
        "karnataka_link": "Largest living reptile; contrast coastal estuarine Saltwater Crocodile (Bhitarkanika) with Karnataka's freshwater Mugger (Ranganathittu).",
        "why_in_news": "Golden Jubilee milestone of India's 1975 UNDP/FAO Crocodile Conservation Project at Bhitarkanika & conflict mitigation.",
        "quick_mcq": {
            "q": "India's iconic 1975 UNDP-assisted crocodile breeding success story (over 1,750 Saltwater Crocodiles today, including white leucistic morphs) centers on:",
            "options": [
                "A) Bhitarkanika National Park (Brahmani–Baitarani delta, Odisha)",
                "B) Gir National Park (Gujarat)",
                "C) Hemis National Park (Ladakh)",
                "D) Silent Valley National Park (Kerala)"
            ],
            "ans": 0,
            "exp": "Bhitarkanika Mangroves (Odisha) is India's premier estuarine sanctuary for Crocodylus porosus alongside Sundarbans and Andaman creeks."
        }
    },
    {
        "id": "species_sarus_crane",
        "name": "Sarus Crane (Antigone antigone)",
        "scientific_name": "Antigone antigone",
        "wiki_title": "Sarus crane",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Keoladeo Ramsar & Tallest Flying Bird",
        "protected_areas": "Keoladeo NP (Rajasthan), Etawah–Mainpuri wetlands (UP), Kheda–Anand (Gujarat)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Sarus_Crane_%28Grus_antigone%29_at_Keoladeo.jpg",
        "iucn_status": "Vulnerable",
        "iucn_badge_color": "#d97706",
        "wpa_schedule": "Schedule IV",
        "cites": "Appendix II",
        "karnataka_link": "World's tallest flying bird (~1.8 m); official State Bird of Uttar Pradesh dependent on shallow freshwater marshes & paddy mosaics.",
        "why_in_news": "Paddy–wetland habitat retention and pesticide impact tracking across Indo-Gangetic Ramsar floodplains.",
        "quick_mcq": {
            "q": "Which Vulnerable wetland bird is the world's TALLEST flying bird (~1.8 m) and breeds inside Keoladeo Ghana & Gangetic floodplains?",
            "options": [
                "A) Great Indian Bustard",
                "B) Sarus Crane (Antigone antigone)",
                "C) Lesser Florican",
                "D) Malabar Pied Hornbill"
            ],
            "ans": 1,
            "exp": "The non-migratory Sarus Crane is the world's tallest flying bird, tightly bound to freshwater marshes and paddy wetlands in UP, Rajasthan & Gujarat."
        }
    },
    {
        "id": "species_black_necked_crane",
        "name": "Black-necked Crane (Grus nigricollis)",
        "scientific_name": "Grus nigricollis",
        "wiki_title": "Black-necked crane",
        "biome": "Himalayan",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Changthang High-Altitude Wetlands & Ladakh State Bird",
        "protected_areas": "Tso Kar Ramsar Complex, Tso Moriri, Hanle & Sangti Valley (Arunachal winter)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/6/63/Black-necked_crane_Tso_Kar.jpg",
        "iucn_status": "Near Threatened",
        "iucn_badge_color": "#0284c7",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "State Bird of Ladakh UT; high-altitude alpine marsh specialist (>4,000 m) pairing summer Changthang nesting with Arunachal wintering.",
        "why_in_news": "Ladakh Ramsar wetland buffer zoning at Startsapuk Tso / Tso Kar to shield nests from free-ranging dogs & unplanned tourism.",
        "quick_mcq": {
            "q": "The Black-necked Crane (Schedule I, State Bird of Ladakh UT) breeds in summer exclusively across high-altitude alpine wetlands above 4,000 m such as:",
            "options": [
                "A) Tso Kar & Tso Moriri (Changthang, Ladakh)",
                "B) Ranganathittu (Mandya, Karnataka)",
                "C) Pulicat Lagoon (AP–TN)",
                "D) Kole Wetlands (Kerala)"
            ],
            "ans": 0,
            "exp": "Grus nigricollis nests in Ladakh's Changthang plateau marshes (Tso Kar / Tso Moriri) and winters in Sangti & Zemithang valleys of Arunachal Pradesh."
        }
    },
    {
        "id": "species_indus_dolphin",
        "name": "Indus River Dolphin (Platanista minor)",
        "scientific_name": "Platanista minor",
        "wiki_title": "Indus river dolphin",
        "biome": "Wetlands / Ramsar",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Harike Beas–Sutlej Confluence & State Aquatic Animal",
        "protected_areas": "Beas Conservation Reserve & Harike Wetland (Punjab)",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/87/Indus_river_dolphin.jpg",
        "iucn_status": "Endangered",
        "iucn_badge_color": "#dc2626",
        "wpa_schedule": "Schedule I",
        "cites": "Appendix I",
        "karnataka_link": "Distinct species from Gangetic Susu; India's tiny surviving relict Indus Dolphin ('Bhulan') pocket thrives in Punjab's Beas–Harike stretch.",
        "why_in_news": "Punjab Beas–Harike river conservation survey and freshwater e-flow management for critically small Indian population.",
        "quick_mcq": {
            "q": "In India, the relict wild population of the Endangered Indus River Dolphin ('Bhulan') survives strictly inside which river–wetland corridor?",
            "options": [
                "A) Beas River & Harike Wetland (Punjab)",
                "B) Chambal River (MP–UP)",
                "C) Mahanadi River (Odisha)",
                "D) Kabini River (Karnataka)"
            ],
            "ans": 0,
            "exp": "Separated historically from the main Indus stem, India's surviving Platanista minor sub-population inhabits the Beas Conservation Reserve above Harike Barrage."
        }
    }
]

# PLACES IN NEWS & INTERACTIVE GEOGRAPHY HOTSPOTS
PLACES_IN_NEWS = [
    {
        "name": "Bab-el-Mandeb & Red Sea",
        "lat": 12.58,
        "lon": 43.33,
        "region": "Middle East / Horn of Africa",
        "importance": "Vital maritime choke point connecting the Red Sea to the Gulf of Aden and the Indian Ocean. Critical for global container shipping and energy trade.",
        "upsc_kea_facts": "Bordered by Yemen to the north-east and Djibouti & Eritrea to the south-west. Connects Suez Canal route with Indian Ocean."
    },
    {
        "name": "Strait of Hormuz",
        "lat": 26.56,
        "lon": 56.25,
        "region": "Persian Gulf",
        "importance": "World's most critical crude oil transit passage connecting Persian Gulf with Gulf of Oman and Arabian Sea.",
        "upsc_kea_facts": "Bordered by Iran (north) and Oman & UAE (south). Handles approximately 21 million barrels of crude oil daily."
    },
    {
        "name": "Prayagraj (Triveni Sangam)",
        "lat": 25.43,
        "lon": 81.84,
        "region": "Uttar Pradesh, India",
        "importance": "Sacred confluence of Ganga, Yamuna, and subterranean Saraswati rivers. Venue of Maha Kumbh 2026.",
        "upsc_kea_facts": "Historical site of Samudragupta's Prayag Prashasti (composed by Harishena) inscribed on an Ashokan sandstone pillar."
    },
    {
        "name": "Indian Naval Academy, Ezhimala",
        "lat": 12.01,
        "lon": 75.21,
        "region": "Kannur District, Kerala",
        "importance": "Premier officer training academy for the Indian Navy and Coast Guard. President Droupadi Murmu reviewed the Autumn Passing Out Parade.",
        "upsc_kea_facts": "Located near Mount Deli along the Arabian Sea. Ancient capital of the Mooshika kings."
    },
    {
        "name": "Chikkamagaluru & Western Ghats",
        "lat": 13.31,
        "lon": 75.77,
        "region": "Karnataka, India",
        "importance": "Coffee capital of India (Baba Budan Giri). Center of ecological debates regarding Western Ghats Kasturirangan report.",
        "upsc_kea_facts": "Home to Mullayanagiri (1,930 m), the highest peak in Karnataka. High weightage for KEA Geography questions."
    },
    {
        "name": "NIMHANS & Bengaluru",
        "lat": 12.93,
        "lon": 77.59,
        "region": "Karnataka, India",
        "importance": "National Institute of Mental Health and Neurosciences inaugurated India's most advanced spectral CT brain health facility.",
        "upsc_kea_facts": "Conferred Institute of National Importance status by Parliament in 2012. Nodal agency for the National Tele-Mental Health Programme (Tele-MANAS)."
    },
    {
        "name": "Vaishali",
        "lat": 25.98,
        "lon": 85.12,
        "region": "Bihar, India",
        "importance": "PM dedicated mega infrastructure and railway works. Historical capital of the Licchavis, hailed as one of the world's earliest republics.",
        "upsc_kea_facts": "Held the Second Buddhist Council in 383 BCE. Birthplace of Lord Mahavira (Kundagrama, Vaishali)."
    }
]

# INTERACTIVE PRACTICE QUIZ (Aligned with User's YouTube Channel "You to UPSC")
DAILY_QUIZ_QUESTIONS = [
    {
        "id": 1,
        "question": "Regarding the Karnataka State Budget 2026-27 (KEA Exam Focus), which statutory body is responsible for monitoring regional allocations under Article 371-J for the Kalyana Karnataka region?",
        "options": [
            "A) Karnataka State Finance Commission (KSFC)",
            "B) Kalyana Karnataka Region Development Board (KKRDB)",
            "C) State Planning Board of Karnataka",
            "D) NITI Aayog Regional Council"
        ],
        "correct_index": 1,
        "explanation": "The Kalyana Karnataka Region Development Board (KKRDB), established under Article 371-J of the Constitution, administers special development funds allocated in the State Budget for the 7 backward northeastern districts of Karnataka."
    },
    {
        "id": 2,
        "question": "Which of the following mountain peaks is the HIGHEST peak in the state of Karnataka?",
        "options": [
            "A) Kudremukh",
            "B) Mullayanagiri",
            "C) Pushpagiri (Kumaraparvatha)",
            "D) Brahmagiri"
        ],
        "correct_index": 1,
        "explanation": "Mullayanagiri, located in the Chandra Drona / Baba Budan Giri range of Chikkamagaluru district, is the highest peak in Karnataka at 1,930 metres (6,330 ft)."
    },
    {
        "id": 3,
        "question": "Under the 'Shakti Scheme' launched by the Government of Karnataka, which category of bus services provides free transportation to women beneficiaries?",
        "options": [
            "A) Airavat Club Class and Flybus",
            "B) Non-premium ordinary and express state transport buses (KSRTC, BMTC, NWKRTC, KKRTC)",
            "C) All interstate luxury private sleeper buses",
            "D) Bengaluru Metro Rail (Namma Metro) only"
        ],
        "correct_index": 1,
        "explanation": "The Shakti Scheme provides 100% free bus travel to domicile women and girl students across Karnataka in ordinary and express city/rural state transport services (KSRTC, BMTC, NWKRTC, KKRTC), excluding luxury premium services like Airavat and Ambari."
    },
    {
        "id": 4,
        "question": "With reference to the National Human Rights Commission (NHRC) of India, which of the following statements is/are correct?\n1. It was established as a statutory body under the Protection of Human Rights Act, 1993.\n2. A retired Judge of the Supreme Court can be appointed as its Chairperson.\n3. It has the power to punish violators of human rights directly with imprisonment.",
        "options": [
            "A) 1 and 2 only",
            "B) 2 and 3 only",
            "C) 1 only",
            "D) 1, 2 and 3"
        ],
        "correct_index": 0,
        "explanation": "Statements 1 and 2 are correct. NHRC is a statutory body under PHRA 1993. Under the 2019 amendment, either a retired Chief Justice of India OR a retired Supreme Court Judge can head it. Statement 3 is incorrect: NHRC does not possess judicial punitive powers; its recommendations are advisory."
    },
    {
        "id": 5,
        "question": "The Bab-el-Mandeb Strait, frequently in current affairs due to maritime commerce security in the Red Sea, directly connects:",
        "options": [
            "A) Persian Gulf and Gulf of Oman",
            "B) Red Sea and Gulf of Aden",
            "C) Mediterranean Sea and Black Sea",
            "D) Arabian Sea and Bay of Bengal"
        ],
        "correct_index": 1,
        "explanation": "Bab-el-Mandeb connects the Red Sea to the Gulf of Aden and the Indian Ocean. It is bounded by Yemen on the Arabian Peninsula and Djibouti and Eritrea on the Horn of Africa."
    }
]

# INLINE STREAM STATEMENT MCQs (Injected smoothly after every 3rd feed card)
INLINE_PRELIMS_MCQS = [
    {
        "id": "mcq_delim",
        "tag": "GS-2 · POLITY TRAP",
        "question": "Consider the following statements regarding Delimitation in India:\n1. Under Article 82, Parliament by law enacts a Delimitation Act after every Census.\n2. The 84th Constitutional Amendment Act, 2001 froze the total Lok Sabha seat allocation across States based on the 1971 Census until the first Census taken after 2026.\n3. Orders of the Delimitation Commission can be modified by Parliament before notification.",
        "options": ["A) 1 and 2 only", "B) 2 and 3 only", "C) 1 only", "D) 1, 2 and 3"],
        "correct_index": 0,
        "explanation": "1 & 2 are correct. Statement 3 is incorrect: Delimitation Commission orders have the force of law and CANNOT be modified or questioned before any court or House of Parliament (Article 329A / Delimitation Act)."
    },
    {
        "id": "mcq_census",
        "tag": "GS-2 · GOVERNANCE",
        "question": "Which Ministry & Constitutional Entry govern the decennial Census of India?\n1. Census is listed under Entry 69 of the Union List (Seventh Schedule).\n2. It is conducted by the Office of the Registrar General and Census Commissioner under the Ministry of Statistics & Programme Implementation.",
        "options": ["A) 1 only", "B) 2 only", "C) Both 1 and 2", "D) Neither 1 nor 2"],
        "correct_index": 0,
        "explanation": "Statement 1 is correct. Statement 2 is incorrect: the Office of the Registrar General & Census Commissioner functions under the Ministry of Home Affairs (MHA), governed by the Census Act, 1948."
    },
    {
        "id": "mcq_atomic",
        "tag": "GS-3 · SCIENCE & ENERGY",
        "question": "In the context of nuclear power reactors such as Rajasthan Atomic Power Project (RAPP) Unit-8 reaching 'First Criticality', what does the term 'Criticality' accurately signify?",
        "options": [
            "A) Emergency shutdown due to core overheating",
            "B) Stage where a nuclear fission chain reaction becomes self-sustaining at a steady neutron rate",
            "C) Maximum commercial electrical output fed to the National Grid",
            "D) Extraction of enriched Plutonium-239 from spent fuel rods"
        ],
        "correct_index": 1,
        "explanation": "Criticality marks the balanced operating condition in which each fission event releases enough neutrons to sustain an ongoing, controlled chain reaction without external neutron sources."
    },
    {
        "id": "mcq_unaids",
        "tag": "GS-2 · HEALTH INDEX",
        "question": "With reference to the UNAIDS '95-95-95' targets endorsed by India under NACP-V, what do the three metrics represent by 2030?",
        "options": [
            "A) 95% vaccine coverage, 95% institutional births, 95% telemedicine access",
            "B) 95% people living with HIV knowing status, 95% on sustained ART, 95% achieving viral suppression",
            "C) 95% reduction in TB deaths, 95% malaria eradication, 95% sickle-cell screening",
            "D) 95% literacy, 95% immunization, 95% sanitation across aspirational districts"
        ],
        "correct_index": 1,
        "explanation": "UNAIDS 95-95-95 aims for 95% of PLHIV knowing their HIV status, 95% of diagnosed individuals receiving antiretroviral therapy (ART), and 95% on ART achieving viral load suppression by 2030."
    },
    {
        "id": "mcq_mrsam",
        "tag": "GS-3 · DEFENCE & SECURITY",
        "question": "Which statements accurately describe the MRSAM (Medium Range Surface-to-Air Missile) system?\n1. It was jointly developed by DRDO and Israel Aerospace Industries (IAI).\n2. It is a supersonic, network-centric interceptor capable of neutralising aerial threats up to ~70 km.",
        "options": ["A) 1 only", "B) 2 only", "C) Both 1 and 2", "D) Neither 1 nor 2"],
        "correct_index": 2,
        "explanation": "Both statements are correct. MRSAM (jointly developed by DRDO & IAI) is deployed across the Indian Army, Navy (LRSAM/Barak-8), and IAF with dedicated MRO hubs in India."
    },
    {
        "id": "mcq_cict",
        "tag": "GS-1 · CULTURE & LANGUAGES",
        "question": "Regarding Classical Languages in India and the Central Institute of Classical Tamil (CICT):\n1. Tamil was the first language conferred Classical Language status by the Government of India in 2004.\n2. Recently, Marathi, Pali, Prakrit, Assamese, and Bengali were also approved for Classical Language status (2024).\n3. CICT functions as an autonomous institute headquartered in Varanasi.",
        "options": ["A) 1 and 2 only", "B) 2 and 3 only", "C) 1 only", "D) 1, 2 and 3"],
        "correct_index": 0,
        "explanation": "Statements 1 & 2 are correct. Statement 3 is incorrect: the Central Institute of Classical Tamil (CICT) is headquartered in Chennai, Tamil Nadu (recently signing an MoU for promotion in Kashi/Varanasi)."
    }
]

# 5-SLIDE VISUAL STORY BRIEFINGS (Triggered on clicking Story Rings)
STORY_SLIDES_KARNATAKA = [
    {
        "tag": "SLIDE 1 / 5 · POLITY",
        "title": "Article 371-J & KKRDB Special Mandate",
        "metric": "₹5,000 Crore Allocation",
        "image_url": "static/images/karnataka_vidhana.jpg",
        "highlight": "Inserted by the 98th Constitutional Amendment Act (2012), Article 371-J grants special provisions for 7 Kalyana Karnataka districts (Kalaburagi, Bidar, Raichur, Koppal, Yadgir, Ballari, Vijayanagara) including reservation in education & state posts."
    },
    {
        "tag": "SLIDE 2 / 5 · ECONOMY",
        "title": "Karnataka Budget 2026-27 & Fiscal Anchor",
        "metric": "₹3.71 Lakh Cr Outlay",
        "image_url": "static/images/economy_trade.jpg",
        "highlight": "Services contribute >64% of Karnataka GSVA alongside >40% of India's IT/software exports. Fiscal deficit stays anchored within the 3.0% GSDP ceiling under the Karnataka Fiscal Responsibility Act (KFRA)."
    },
    {
        "tag": "SLIDE 3 / 5 · GEOGRAPHY",
        "title": "Western Ghats & Mullayanagiri Peak",
        "metric": "1,930 m Highest Peak",
        "image_url": "static/species/asian_elephant.jpg",
        "highlight": "Mullayanagiri (Chikkamagaluru, Baba Budan Giri range) is Karnataka's highest peak. Bandipur & Nagarahole lead India's Project Tiger landscapes; Sharavathi & Kali generate clean hydro power."
    },
    {
        "tag": "SLIDE 4 / 5 · WATER & DAMS",
        "title": "Cauvery CWRC & Upper Krishna Project",
        "metric": "151.75 TMC Linganamakki",
        "image_url": "static/images/dam_cauvery_krs.jpg",
        "highlight": "Cauvery originates at Talakaveri (Kodagu) and feeds KRS Dam (Sir M. Visvesvaraya, 1932). Almatti Dam anchors Upper Krishna Project monitored under KWDT-II; Tungabhadra Dam serves Kalyana Karnataka."
    },
    {
        "tag": "SLIDE 5 / 5 · WELFARE & TECH",
        "title": "Shakti Scheme, NIMHANS & Challakere",
        "metric": "100+ Cr Zero-Fare Rides",
        "image_url": "static/images/nimhans_mental_health.jpg",
        "highlight": "Shakti guarantees non-premium KSRTC/BMTC bus transit for women. Bengaluru's NIMHANS anchors national Tele-MANAS, while Chitradurga's Challakere hosts ISRO, DRDO ATR, BARC & IISc R&D clusters."
    }
]

