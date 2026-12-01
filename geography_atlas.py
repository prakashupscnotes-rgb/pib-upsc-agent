"""
Comprehensive UPSC & KEA Geographic Atlas & Hotspot Database:
- Karnataka Complete Atlas (All 31 Districts, Rivers, Mega Dams, National Parks, Peaks)
- India National Atlas (Major Rivers, Dams, Himalayan Passes, Prominent Peaks)
- World Strategic Geography (World Peaks, Mountain Ranges, Global Straits, Ocean Currents, Vegetation Biomes)
"""

KARNATAKA_DISTRICTS = [
    {"name": "Bengaluru Urban", "hq": "Bengaluru", "division": "Bengaluru", "facts": "Silicon Valley of India; highest population density, IT/BT capital, NIMHANS, ISRO HQ."},
    {"name": "Bengaluru Rural", "hq": "Doddaballapura", "division": "Bengaluru", "facts": "Kempegowda International Airport (Devanahalli); silk and horticulture hub."},
    {"name": "Ramanagara", "hq": "Ramanagara", "division": "Bengaluru", "facts": "Silk City (Reshme Nagara); Closepet granites, Ramadevarabetta Vulture Sanctuary."},
    {"name": "Kolar", "hq": "Kolar", "division": "Bengaluru", "facts": "Land of Gold (KGF); leading milk and tomato producing district."},
    {"name": "Chikkaballapura", "hq": "Chikkaballapura", "division": "Bengaluru", "facts": "Birthplace of Sir M. Visvesvaraya (Muddenahalli); Nandi Hills."},
    {"name": "Tumakuru", "hq": "Tumakuru", "division": "Bengaluru", "facts": "Kalpataru Nadu (Coconut land); Pavagada Mega Solar Park (2,050 MW), Siddaganga Matha."},
    {"name": "Shivamogga", "hq": "Shivamogga", "division": "Bengaluru", "facts": "Gateway of Malnad; Jog Falls (Sharavathi river), Linganamakki Dam, Kuvempu's Kuppalli."},
    {"name": "Chitradurga", "hq": "Chitradurga", "division": "Bengaluru", "facts": "Fort City (Kallina Kote / 7-ring fort); Onake Obavva legacy, wind power hub, Vani Vilasa Sagara."},
    {"name": "Davanagere", "hq": "Davanagere", "division": "Bengaluru", "facts": "Manchester of Karnataka; famous Davanagere Benne Dosa, textile center on Tungabhadra."},
    {"name": "Mysuru", "hq": "Mysuru", "division": "Mysuru", "facts": "Heritage Capital of Karnataka; Mysuru Palace, Chamundi Hill, KRS Dam (Brindavan Gardens)."},
    {"name": "Mandya", "hq": "Mandya", "division": "Mysuru", "facts": "Sugar City (Sakkare Nadu); Ranganathittu Bird Sanctuary, Shivanasamudra Falls."},
    {"name": "Hassan", "hq": "Hassan", "division": "Mysuru", "facts": "Architecture capital; Hoysala temples of Belur and Halebidu (UNESCO World Heritage), Gorur Dam."},
    {"name": "Chikkamagaluru", "hq": "Chikkamagaluru", "division": "Mysuru", "facts": "Coffee Land of India; Mullayanagiri (highest peak in Karnataka, 1,930 m), Kudremukh, Bhadra Reserve."},
    {"name": "Kodagu", "hq": "Madikeri", "division": "Mysuru", "facts": "Kashmir of Karnataka; birthplace of River Kaveri (Talakaveri), coffee, pepper, martial culture."},
    {"name": "Dakshina Kannada", "hq": "Mangaluru", "division": "Mysuru", "facts": "Cradle of Indian Banking; New Mangalore Port (NMPT), Netravati river mouth, coastal trade."},
    {"name": "Udupi", "hq": "Udupi", "division": "Mysuru", "facts": "Krishna Matha; Malpe Beach and St. Mary's Island (columnar basaltic lava geological monument)."},
    {"name": "Chamarajanagar", "hq": "Chamarajanagar", "division": "Mysuru", "facts": "Southernmost district; Bandipur National Park, BRT Tiger Reserve, Male Mahadeshwara Hills."},
    {"name": "Belagavi", "hq": "Belagavi", "division": "Belagavi", "facts": "Second capital (Suvarna Vidhana Soudha); Kittur Rani Chennamma legacy, Hidkal Dam on Ghataprabha."},
    {"name": "Bagalkote", "hq": "Bagalkote", "division": "Belagavi", "facts": "Cradle of temple architecture; Badami cave temples, Aihole, Pattadakal (UNESCO World Heritage)."},
    {"name": "Vijayapura", "hq": "Vijayapura", "division": "Belagavi", "facts": "Adil Shahi heritage; Gol Gumbaz (whispering gallery), Almatti Dam (Lal Bahadur Shastri Reservoir)."},
    {"name": "Dharwad", "hq": "Dharwad", "division": "Belagavi", "facts": "Cultural & educational capital; Dharwad Peda, Karnatak University, IIT Dharwad."},
    {"name": "Gadag", "hq": "Gadag-Betageri", "division": "Belagavi", "facts": "First Co-operative movement in Asia (Kanaginahal); Western Chalukya temples, printing press hub."},
    {"name": "Haveri", "hq": "Haveri", "division": "Belagavi", "facts": "Cardamom garland city (Yelakki Ooru); Byadgi Chilli (GI tag), Santa Shishunala Sharifa shrine."},
    {"name": "Uttara Kannada", "hq": "Karwar", "division": "Belagavi", "facts": "Largest forest district; Kali river, Supa Dam, Kaiga Atomic Power Station, Dandeli-Anshi Tiger Reserve."},
    {"name": "Ballari", "hq": "Ballari", "division": "Kalaburagi", "facts": "Iron ore capital; Sandur Manganese & Iron Ores, historical fort."},
    {"name": "Vijayanagara", "hq": "Hosapete", "division": "Kalaburagi", "facts": "31st District of Karnataka (carved from Ballari); UNESCO World Heritage Hampi, Tungabhadra Dam."},
    {"name": "Koppal", "hq": "Koppal", "division": "Kalaburagi", "facts": "Kinhal craft (GI tag); Anegundi (Kishkindha in Ramayana), rice bowl on Tungabhadra."},
    {"name": "Raichur", "hq": "Raichur", "division": "Kalaburagi", "facts": "Raichur Doab (fertile land between Krishna & Tungabhadra); Raichur Thermal Power Station (RTPS)."},
    {"name": "Kalaburagi", "hq": "Kalaburagi", "division": "Kalaburagi", "facts": "Tur Bowl of Karnataka (Kalaburagi Red Gram GI tag); Bahmani capital, Gulbarga Fort, Central University."},
    {"name": "Yadgir", "hq": "Yadgir", "division": "Kalaburagi", "facts": "Uranium deposits in Gogi; Shorapur Sansthana, Krishna and Bhima river confluence."},
    {"name": "Bidar", "hq": "Bidar", "division": "Kalaburagi", "facts": "Crown of Karnataka; Bidriware metallic craft (GI tag), Mahmud Gawan Madrasa, Gurudwara Nanak Jhira."}
]

KARNATAKA_RIVERS_DAMS = [
    {"name": "KRS Dam (Krishna Raja Sagara)", "river": "Kaveri", "lat": 12.42, "lon": 76.57, "district": "Mandya", "facts": "Built by Sir M. Visvesvaraya under Nalvadi Krishnaraja Wadiyar (1932); Brindavan Gardens."},
    {"name": "Almatti Dam (Lal Bahadur Shastri Res.)", "river": "Krishna", "lat": 16.33, "lon": 75.88, "district": "Vijayapura/Bagalkote", "facts": "Main reservoir of the Upper Krishna Project (UKP); key irrigation lifeline of Northern Karnataka."},
    {"name": "Tungabhadra Dam (Pampa Sagara)", "river": "Tungabhadra", "lat": 15.26, "lon": 76.34, "district": "Vijayanagara", "facts": "Interstate project with Andhra Pradesh; irrigates Raichur, Ballari, and Koppal."},
    {"name": "Linganamakki Dam", "river": "Sharavathi", "lat": 14.19, "lon": 74.84, "district": "Shivamogga", "facts": "Feeds Mahatma Gandhi Hydroelectric Project and Sharavathi Generating Station; near Jog Falls."},
    {"name": "Supa Dam", "river": "Kali", "lat": 15.28, "lon": 74.53, "district": "Uttara Kannada", "facts": "Second largest dam in Karnataka; concrete gravity dam powering Kali Hydroelectric Project."},
    {"name": "Gorur Dam", "river": "Hemavathi", "lat": 12.78, "lon": 76.05, "district": "Hassan", "facts": "Constructed across River Hemavathi, an important tributary of Kaveri."},
    {"name": "Kabini Dam", "river": "Kabini", "lat": 11.97, "lon": 76.35, "district": "Mysuru", "facts": "Located near HD Kote; crucial drinking water supply for Bengaluru and Mysuru; rich wildlife catchment."},
    {"name": "Vani Vilasa Sagara (Mari Kanive)", "river": "Vedavathi", "lat": 13.98, "lon": 76.47, "district": "Chitradurga", "facts": "Oldest modern dam in Karnataka (1907); built by Mysore royalty before independence."}
]

KARNATAKA_NATIONAL_PARKS = [
    {"name": "Bandipur National Park", "lat": 11.66, "lon": 76.62, "type": "Tiger Reserve", "facts": "Established under Project Tiger in 1973; part of Nilgiri Biosphere Reserve; highest tiger and elephant density."},
    {"name": "Nagarahole National Park", "lat": 12.02, "lon": 76.15, "type": "Tiger Reserve", "facts": "Also known as Rajiv Gandhi NP; Kabini river separates it from Bandipur; major Asiatic elephant habitat."},
    {"name": "Kudremukh National Park", "lat": 13.21, "lon": 75.25, "type": "National Park", "facts": "Shola-grassland ecosystem in the Western Ghats; iron ore mining permanently banned by Supreme Court."},
    {"name": "Anshi National Park (Kali Tiger Reserve)", "lat": 15.00, "lon": 74.37, "type": "Tiger Reserve", "facts": "Dense evergreen rainforest along Kali river; home to rare Black Panther (melanistic leopard)."},
    {"name": "Bannerghatta National Park", "lat": 12.80, "lon": 77.57, "type": "Biological Park", "facts": "Located just 22 km south of Bengaluru; hosts India's first butterfly park and elephant sanctuary."}
]

INDIA_PASSES_PEAKS_DAMS = [
    {"name": "Tehri Dam (Uttarakhand)", "category": "Mega Dam", "lat": 30.37, "lon": 78.48, "facts": "Highest dam in India (260.5 m); rock and earth-fill embankment on the Bhagirathi river."},
    {"name": "Bhakra Nangal Dam (Himachal/Punjab)", "category": "Mega Dam", "lat": 31.41, "lon": 76.43, "facts": "Concrete gravity dam on the Sutlej river; reservoir is Gobind Sagar."},
    {"name": "Sardar Sarovar Dam (Gujarat)", "category": "Mega Dam", "lat": 21.83, "lon": 73.74, "facts": "Gravity dam on Narmada River; provides irrigation to Gujarat and Rajasthan."},
    {"name": "Hirakud Dam (Odisha)", "category": "Mega Dam", "lat": 21.52, "lon": 83.87, "facts": "Longest earthen dam in the world (25.8 km) built across River Mahanadi."},
    {"name": "Zoji La Pass", "category": "Himalayan Pass", "lat": 34.28, "lon": 75.50, "facts": "Strategic mountain pass in Ladakh (3,528 m); connects Srinagar with Kargil and Leh; Zojila Tunnel underway."},
    {"name": "Shipki La Pass", "category": "Himalayan Pass", "lat": 31.81, "lon": 78.74, "facts": "Himachal Pradesh border pass with Tibet; River Sutlej enters India through this gorge."},
    {"name": "Nathu La Pass", "category": "Himalayan Pass", "lat": 27.38, "lon": 88.83, "facts": "Sikkim border pass (4,310 m) with Tibet; offshoot of historic Old Silk Route; reopened for trade in 2006."},
    {"name": "Lipulekh Pass", "category": "Himalayan Pass", "lat": 30.23, "lon": 81.04, "facts": "Tri-junction between India (Uttarakhand), Nepal, and China; Kailash Mansarovar pilgrimage route."},
    {"name": "Kanchenjunga (8,586 m)", "category": "Peak", "lat": 27.70, "lon": 88.14, "facts": "Third highest mountain in the world; highest in sovereign India; UNESCO Mixed World Heritage Site."},
    {"name": "Anamudi (2,695 m)", "category": "Peak", "lat": 10.17, "lon": 77.06, "facts": "Highest peak in Western Ghats and entire South India; located in Eravikulam National Park, Kerala."}
]

WORLD_GEOGRAPHY_HOTSPOTS = [
    {"name": "Mount Everest (8,848.86 m)", "category": "World Peak", "lat": 27.98, "lon": 86.92, "facts": "Highest peak on Earth; located in Mahalangur Himal sub-range of the Himalayas on Nepal-China border."},
    {"name": "Aconcagua (6,961 m)", "category": "World Peak", "lat": -32.65, "lon": -70.01, "facts": "Highest peak in the Western and Southern Hemispheres; located in the Andes range (Argentina)."},
    {"name": "Mount Kilimanjaro (5,895 m)", "category": "World Peak", "lat": -3.06, "lon": 37.35, "facts": "Highest free-standing mountain in the world; dormant stratovolcano in Tanzania, Africa."},
    {"name": "Strait of Malacca", "category": "Strategic Strait", "lat": 2.50, "lon": 101.50, "facts": "Main maritime corridor between the Indian and Pacific Oceans; handles over 25% of global traded goods."},
    {"name": "Bab-el-Mandeb Strait", "category": "Strategic Strait", "lat": 12.58, "lon": 43.33, "facts": "Connects Red Sea to Gulf of Aden; Yemen and Djibouti coastlines; critical Suez Canal maritime gate."},
    {"name": "Strait of Hormuz", "category": "Strategic Strait", "lat": 26.56, "lon": 56.25, "facts": "World's most critical oil transit chokepoint between Persian Gulf and Gulf of Oman (Iran / Oman)."},
    {"name": "Strait of Gibraltar", "category": "Strategic Strait", "lat": 35.96, "lon": -5.60, "facts": "Connects Atlantic Ocean to Mediterranean Sea; separates Spain (Europe) from Morocco (Africa)."},
    {"name": "Gulf Stream & North Atlantic Drift", "category": "Ocean Current", "lat": 35.00, "lon": -60.00, "facts": "Powerful warm current originating in Gulf of Mexico; keeps ports of Western & Northern Europe ice-free in winter."},
    {"name": "Peru / Humboldt Current", "category": "Ocean Current", "lat": -15.00, "lon": -80.00, "facts": "Cold current along Western South America; responsible for creating the hyper-arid Atacama Desert; disrupted by El Niño."},
    {"name": "Benguela Current", "category": "Ocean Current", "lat": -25.00, "lon": 12.00, "facts": "Cold ocean current along the southwest coast of Africa; directly creates the Namib Desert desiccation."}
]

WORLD_VEGETATION_BIOMES = [
    {
        "biome": "Tropical Rainforest (Selvas)",
        "regions": "Amazon Basin, Congo Basin, Indo-Malayan realm, Western Ghats (India)",
        "climate": "High temperatures (25-30°C) and heavy rainfall throughout the year (>200 cm); no dry season.",
        "characteristics": "Multi-layered dense canopy (Emergent, Canopy, Understory, Forest Floor); highest terrestrial biodiversity; epiphytes and lianas abundant; laterite soils prone to heavy leaching."
    },
    {
        "biome": "Savanna / Tropical Grassland",
        "regions": "Llanos (Venezuela), Campos (Brazil), African Savannas, parts of Deccan Plateau",
        "climate": "Distinct alternating wet and dry seasons; annual rainfall 75-150 cm.",
        "characteristics": "Coarse tall grasses (elephant grass) with scattered drought-resistant deciduous trees (acacias, baobabs); 'Big Game Country' supporting huge herbivore-carnivore food webs."
    },
    {
        "biome": "Mediterranean Biome",
        "regions": "Mediterranean coast, Central California, Central Chile, Cape Province (South Africa), SW Australia",
        "climate": "Dry hot summers and mild, rainy winters; influenced by shifting subtropical high-pressure belts.",
        "characteristics": "Sclerophyllous vegetation with thick waxy leaves, gnarled bark (chaparral, maquis, cork oak); world's orchard known for citrus fruits, olives, viticulture (grapes)."
    },
    {
        "biome": "Taiga / Boreal Coniferous Forest",
        "regions": "Circumpolar belt across Northern Eurasia (Siberia) and North America (Canada, Alaska)",
        "climate": "Extremely cold prolonged winters and short mild summers; low precipitation mostly as snow.",
        "characteristics": "Monoculture stands of needle-leaved evergreen softwoods (pine, spruce, fir, larch); acidic, nutrient-poor Podzol soils; world's leading source of softwood pulp and timber."
    },
    {
        "biome": "Tundra Biome",
        "regions": "Arctic fringe north of Arctic Circle, tree line in Eurasia and North America",
        "climate": "Polar climate with freezing temperatures most of the year; continuous daylight in short summer.",
        "characteristics": "Treeless biome; presence of permanently frozen subsoil (Permafrost); dwarf shrubs, sedges, mosses, and lichens (reindeer moss); fauna includes musk ox, arctic fox, caribou."
    }
]

INDIA_RAMSAR_SITES = [
    {
        "id": "chilika",
        "name": "Chilika Lake (Odisha)",
        "state": "Odisha",
        "lat": 19.7186,
        "lon": 85.3186,
        "river_basin": "Mahanadi Delta / Bay of Bengal Lagoon",
        "designated": "1981 (India's 1st Ramsar Site alongside Keoladeo)",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2019 · Montreux Record Removal & Brackish Lagoon",
        "unique_features": "Asia's largest brackish water lagoon and wintering ground for migratory birds along the Central Asian Flyway. Nalaban Bird Sanctuary lies inside the lagoon; removed from Montreux Record in 2002 after hydrological restoration.",
        "animal_name": "Irrawaddy Dolphin",
        "animal_scientific": "Orcaella brevirostris",
        "animal_wiki": "Irrawaddy dolphin",
        "iucn": "Endangered",
        "wpa": "Schedule I",
        "animal_note": "Chilika supports the largest lagoon population (~150+) of freshwater-brackish Irrawaddy dolphins in the world.",
        "quick_mcq": {
            "q": "Which Indian Ramsar wetland was placed on the Montreux Record in 1993 due to siltation, and subsequently removed in 2002 after successful ecological restoration?",
            "options": ["A) Loktak Lake", "B) Chilika Lake", "C) Keoladeo National Park", "D) Harike Wetland"],
            "ans": 1,
            "exp": "Chilika Lake (Odisha) was removed from the Montreux Record in 2002 after opening a new lagoon mouth restored salinity & Irrawaddy dolphin habitats. Loktak & Keoladeo remain on the Record."
        }
    },
    {
        "id": "loktak",
        "name": "Loktak Lake & Keibul Lamjao (Manipur)",
        "state": "Manipur",
        "lat": 24.5594,
        "lon": 93.8147,
        "river_basin": "Manipur / Imphal River Basin",
        "designated": "1990 (Montreux Record Site)",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2019 · Phumdis & Keibul Lamjao Floating NP",
        "unique_features": "Largest natural freshwater lake in Northeast India, famed for floating biomass rings called 'Phumdis' anchoring Keibul Lamjao — the world's only floating National Park.",
        "animal_name": "Sangai (Brow-antlered Deer)",
        "animal_scientific": "Rucervus eldii",
        "animal_wiki": "Eld's deer",
        "iucn": "Endangered",
        "wpa": "Schedule I",
        "animal_note": "Manipur's state animal, locally known as the 'Dancing Deer' because its delicate gait balances across buoyant Phumdi mats.",
        "quick_mcq": {
            "q": "Keibul Lamjao National Park, the only natural wild habitat of the Endangered Sangai (Brow-antlered Deer), rests atop floating 'Phumdis' in:",
            "options": ["A) Deepor Beel, Assam", "B) Loktak Lake, Manipur", "C) Rudrasagar Lake, Tripura", "D) Wular Lake, Kashmir"],
            "ans": 1,
            "exp": "Keibul Lamjao floats on buoyant organic Phumdi vegetation on Loktak Lake in Bishnupur district, Manipur."
        }
    },
    {
        "id": "vikramshila",
        "name": "Upper Ganga & Vikramshila Dolphin Corridor",
        "state": "Uttar Pradesh / Bihar",
        "lat": 25.2528,
        "lon": 86.9842,
        "river_basin": "Ganga River Basin (Brijghat to Narora / Bhagalpur)",
        "designated": "2005 (Upper Ganga Ramsar) · Project Dolphin",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2020 · Gharial & River Dolphin Overlap",
        "unique_features": "Critical freshwater riverine stretch sustaining free-flowing meanders, sandbanks for Gharial & softshell turtles, and acoustic navigation corridors for freshwater cetaceans.",
        "animal_name": "Gangetic River Dolphin (Susu)",
        "animal_scientific": "Platanista gangetica",
        "animal_wiki": "South Asian river dolphin",
        "iucn": "Endangered",
        "wpa": "Schedule I",
        "animal_note": "India's National Aquatic Animal (2009); essentially blind, hunting strictly through ultrasonic echolocation clicks in murky Ganga waters.",
        "quick_mcq": {
            "q": "Which combination represents India's only designated Gangetic Dolphin Wildlife Sanctuary and its Ramsar stretch in UP?",
            "options": [
                "A) Vikramshila (Bihar) & Upper Ganga Brijghat–Narora (UP)",
                "B) Nalsarovar (Gujarat) & Kolleru (AP)",
                "C) Sasthamkotta (Kerala) & Bhoj (MP)",
                "D) Ranganathittu (Karnataka) & Pong Dam (HP)"
            ],
            "ans": 0,
            "exp": "Vikramshila Gangetic Dolphin Sanctuary (Bhagalpur, Bihar) and Upper Ganga River (Brijghat-Narora, UP) protect prime Susu habitats."
        }
    },
    {
        "id": "bhitarkanika",
        "name": "Bhitarkanika Mangroves (Odisha)",
        "state": "Odisha",
        "lat": 20.7200,
        "lon": 86.8700,
        "river_basin": "Brahmani–Baitarani River Delta",
        "designated": "2002",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2022 · Gahirmatha Turtle Rookery & Baitarani Delta",
        "unique_features": "Second largest mangrove ecosystem in India, bordering Gahirmatha Marine Sanctuary — the world's largest mass nesting beach (Arribada) for Olive Ridley Sea Turtles.",
        "animal_name": "Saltwater Crocodile",
        "animal_scientific": "Crocodylus porosus",
        "animal_wiki": "Saltwater crocodile",
        "iucn": "Least Concern",
        "wpa": "Schedule I",
        "animal_note": "Home to >1,750 estuarine crocodiles (including rare white 'Sankhua' leucistic individuals) protected since India's 1975 UNDP crocodile project.",
        "quick_mcq": {
            "q": "Bhitarkanika Mangroves, renowned for Giant Saltwater Crocodiles and Olive Ridley nesting at Gahirmatha, lies at the deltaic confluence of:",
            "options": [
                "A) Krishna and Godavari rivers",
                "B) Brahmani and Baitarani rivers",
                "C) Narmada and Tapi rivers",
                "D) Periyar and Pamba rivers"
            ],
            "ans": 1,
            "exp": "Bhitarkanika in Kendrapara (Odisha) is nourished by the Brahmani, Baitarani, and Dhamra estuarine channels."
        }
    },
    {
        "id": "sundarbans",
        "name": "Sundarbans Wetland (West Bengal)",
        "state": "West Bengal",
        "lat": 21.9497,
        "lon": 88.8980,
        "river_basin": "Ganga–Brahmaputra–Meghna Tidal Delta",
        "designated": "2019 (India's Largest Ramsar Site — 4,230 sq km)",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2020 · Largest Indian Ramsar Site",
        "unique_features": "World's largest contiguous mangrove forest (UNESCO World Heritage Site) acting as a biological cyclone barrier for Eastern India and hosting unique intertidal Royal Bengal Tigers.",
        "animal_name": "Royal Bengal Tiger (Sundarbans Ecotype)",
        "animal_scientific": "Panthera tigris tigris",
        "animal_wiki": "Bengal tiger",
        "iucn": "Endangered",
        "wpa": "Schedule I",
        "animal_note": "Swimming tigers uniquely adapted to saline tidal creeks, pneumatophore roots (Sundari/Heritiera fomes), and aquatic ambush hunting.",
        "quick_mcq": {
            "q": "Which Indian wetland holds the distinction of being India's SINGLE LARGEST Ramsar Site by geographic area?",
            "options": ["A) Chilika Lake", "B) Vembanad-Kol", "C) Sundarbans Wetland", "D) Sambhar Lake"],
            "ans": 2,
            "exp": "Designated in 2019, the Indian Sundarbans Wetland spans 4,230 sq km, making it India's largest Ramsar wetland."
        }
    },
    {
        "id": "deepor_beel",
        "name": "Deepor Beel Floodplain Wetland (Assam)",
        "state": "Assam",
        "lat": 26.1200,
        "lon": 91.6583,
        "river_basin": "Brahmaputra South Bank / Guwahati",
        "designated": "2002",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims · Brahmaputra Floodplain & Oxbow Beels",
        "unique_features": "Permanent freshwater oxbow lake acting as Guwahati's sole stormwater sponge and critical elephant-migration wetland alongside Rani Reserve Forest.",
        "animal_name": "Greater One-Horned Rhinoceros",
        "animal_scientific": "Rhinoceros unicornis",
        "animal_wiki": "Indian rhinoceros",
        "iucn": "Vulnerable",
        "wpa": "Schedule I",
        "animal_note": "Flagship megaherbivore of Assam's Brahmaputra floodplains (Deepor Beel–Pobitora–Kaziranga corridor), celebrated globally under New Delhi Rhino Declaration.",
        "quick_mcq": {
            "q": "Deepor Beel, an important Ramsar Site and BirdLife IBA in Assam formed by an abandoned channel of the Brahmaputra, serves ecologically as:",
            "options": [
                "A) Hypersaline desert salt pan",
                "B) Guwahati's natural stormwater flood sponge & elephant-corridor floodplain lake",
                "C) Glacial moraine-dammed tarn at 4,800 m",
                "D) Tidal coral lagoon"
            ],
            "ans": 1,
            "exp": "Deepor Beel is a permanent freshwater oxbow wetland along the Brahmaputra valley anchoring urban flood buffering & Rani Forest wildlife corridors."
        }
    },
    {
        "id": "ranganathittu",
        "name": "Ranganathittu Bird Sanctuary (Karnataka)",
        "state": "Karnataka (Mandya)",
        "lat": 12.4244,
        "lon": 76.6563,
        "river_basin": "River Cauvery (6 Rocky Islets)",
        "designated": "2022 (Karnataka's Flagship Ramsar Wetland)",
        "is_karnataka": True,
        "pyq_tag": "KEA / KPSC 2023–24 · Karnataka's 1st Ramsar Site (Mandya)",
        "unique_features": "Cluster of 6 ecologically rich islets on River Kaveri near Srirangapatna supporting >30% of Karnataka's mugger crocodile nestlings and colonial heronries.",
        "animal_name": "Smooth-Coated Otter",
        "animal_scientific": "Lutrogale perspicillata",
        "animal_wiki": "Smooth-coated otter",
        "iucn": "Vulnerable",
        "wpa": "Schedule I",
        "animal_note": "Apex freshwater bio-indicator thriving across Cauvery's riparian bamboo islands alongside Spot-billed Pelicans and Marsh Muggers.",
        "quick_mcq": {
            "q": "Ranganathittu Bird Sanctuary, Karnataka's first wetland inscribed under the Ramsar Convention (2022), is formed along six islets of which river?",
            "options": ["A) Tungabhadra", "B) Sharavathi", "C) Kaveri (Cauvery)", "D) Kali"],
            "ans": 2,
            "exp": "Located near Srirangapatna in Mandya district, Ranganathittu sits on River Kaveri islets protecting Spot-billed Pelicans, Muggers & Smooth-coated Otters."
        }
    },
    {
        "id": "keoladeo",
        "name": "Keoladeo National Park (Rajasthan)",
        "state": "Rajasthan (Bharatpur)",
        "lat": 27.1593,
        "lon": 77.5231,
        "river_basin": "Gambhir–Banganga Floodplain",
        "designated": "1981 (Montreux Record Site)",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2018 · Montreux Record & Artificial Marsh",
        "unique_features": "Man-made seasonal freshwater marsh mosaic along the Central Asian Flyway; UNESCO World Heritage Site supporting >360 avian species.",
        "animal_name": "Sarus Crane",
        "animal_scientific": "Grus antigone",
        "animal_wiki": "Sarus crane",
        "iucn": "Vulnerable",
        "wpa": "Schedule IV",
        "animal_note": "World's tallest flying bird (~1.8 m), famed for lifelong pair bonding and wetland nesting inside Bharatpur's seasonal marshes.",
        "quick_mcq": {
            "q": "Which pair of Indian Ramsar wetlands BOTH remain listed on the Montreux Record for ecological character changes?",
            "options": [
                "A) Chilika & Ranganathittu",
                "B) Keoladeo National Park & Loktak Lake",
                "C) Harike & Sundarbans",
                "D) Bhitarkanika & Tso Kar"
            ],
            "ans": 1,
            "exp": "Keoladeo (1990) and Loktak Lake (1993) remain the two Indian wetlands on the Montreux Record; Chilika was delisted in 2002."
        }
    },
    {
        "id": "harike",
        "name": "Harike Wetland (Punjab)",
        "state": "Punjab",
        "lat": 31.1580,
        "lon": 74.9800,
        "river_basin": "Confluence of Beas & Sutlej Rivers",
        "designated": "1990",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2020 · Indus Dolphin & River Confluence",
        "unique_features": "Largest man-made shallow riverine wetland in Northern India formed behind Harike Barrage; feeds Rajasthan's Indira Gandhi Canal.",
        "animal_name": "Indus River Dolphin (Bhulan)",
        "animal_scientific": "Platanista minor",
        "animal_wiki": "Indus river dolphin",
        "iucn": "Endangered",
        "wpa": "Schedule I",
        "animal_note": "Punjab's State Aquatic Animal; India's only surviving relict Indus River Dolphin population inhabits the Harike–Beas Conservation Reserve.",
        "quick_mcq": {
            "q": "Which UPSC PYQ-tested wetland lies right at the confluence of the Beas and Sutlej rivers in Punjab and protects the Endangered Indus River Dolphin?",
            "options": ["A) Renuka Wetland", "B) Harike Wetland", "C) Kanjli Wetland", "D) Ropar Wetland"],
            "ans": 1,
            "exp": "Harike Barrage (Tarn Taran, Punjab) sits at the Beas–Sutlej confluence and is home to India's relict Indus River Dolphin (Platanista minor)."
        }
    },
    {
        "id": "tso_kar",
        "name": "Tso Kar Wetland Complex (Ladakh)",
        "state": "Ladakh UT",
        "lat": 33.3100,
        "lon": 78.0000,
        "river_basin": "Changthang High-Altitude Endorheic Basin (4,530 m)",
        "designated": "2020",
        "is_karnataka": False,
        "pyq_tag": "UPSC Prelims 2021 · Startsapuk Tso Twin Lakes & Changthang",
        "unique_features": "Twin high-altitude lakes: freshwater Startsapuk Tso and hypersaline Tso Kar ('White Lake' from mineral efflorescence); crucial staging hub in Ladakh.",
        "animal_name": "Black-necked Crane",
        "animal_scientific": "Grus nigricollis",
        "animal_wiki": "Black-necked crane",
        "iucn": "Near Threatened",
        "wpa": "Schedule I",
        "animal_note": "Ladakh's State Bird; breeds exclusively at >4,000 m Tibetan Plateau/Changthang wetlands such as Tso Kar and Tso Moriri.",
        "quick_mcq": {
            "q": "The Tso Kar Wetland Complex in Ladakh pairs hypersaline Tso Kar ('White Lake') with which interconnected freshwater lake basin?",
            "options": ["A) Startsapuk Tso", "B) Pangong Tso", "C) Tsomgo Lake", "D) Gurudongmar"],
            "ans": 0,
            "exp": "Tso Kar Ramsar Complex comprises freshwater Startsapuk Tso (south) feeding hypersaline Tso Kar (north) at 4,530 m in Changthang."
        }
    }
]

KARNATAKA_PROTECTED_WETLANDS = [
    {"name": "Ranganathittu Bird Sanctuary (Ramsar)", "district": "Mandya", "type": "Ramsar Wetland · Cauvery Islets", "lat": 12.4244, "lon": 76.6563, "facts": "Karnataka's flagship Ramsar site; Mugger crocodiles, Smooth-coated Otters & Spot-billed Pelicans."},
    {"name": "Aghanashini Estuary (Proposed Ramsar)", "district": "Uttara Kannada", "type": "Ramsar Site · Brackish Estuary", "lat": 14.5167, "lon": 74.3500, "facts": "Unregulated West-flowing river estuary sustaining mangrove crabs, bivalves & Gazni saline rice cultivation."},
    {"name": "Magadi Kere Conservation Reserve", "district": "Gadag", "type": "Ramsar Wetland · Wetland Tank", "lat": 15.2250, "lon": 75.5200, "facts": "Man-made inland wetland declared Ramsar site (2024); major wintering sanctuary for Bar-headed Geese."},
    {"name": "Ankasamudra Bird Conservation Reserve", "district": "Vijayanagara", "type": "Ramsar Wetland · Deccan Tank", "lat": 14.9500, "lon": 76.1900, "facts": "15th-century Vijayanagara era irrigation tank inscribed as Karnataka Ramsar site; Painted Stork & Black-headed Ibis roosts."},
    {"name": "Attiveri Bird Sanctuary", "district": "Uttara Kannada / Dharwad border", "type": "Sanctuary", "lat": 14.9600, "lon": 75.0400, "facts": "Situated across Tayur riverlet near Mundgod; attracts migratory waterbirds from 22 countries."}
]


