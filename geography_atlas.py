"""
Comprehensive UPSC & KEA Geographic Atlas & Hotspot Database:
- Karnataka Complete Atlas (All 31 Districts, Rivers, Mega Dams, National Parks, Peaks)
- India National Atlas (Major Rivers, Dams, Himalayan Passes, Prominent Peaks)
- World Strategic Geography (World Peaks, Mountain Ranges, Global Straits, Ocean Currents, Vegetation Biomes)
"""

KARNATAKA_DISTRICTS = [
    {"name": "Bengaluru Urban", "hq": "Bengaluru", "division": "Bengaluru", "lat": 12.9716, "lon": 77.5946, "img": "static/images/karnataka_vidhana.jpg", "facts": "Silicon Valley of India; Vidhana Soudha ₹3.71 Lakh Cr Budget, NIMHANS Tele-MANAS & ISRO HQ."},
    {"name": "Bengaluru Rural", "hq": "Doddaballapura", "division": "Bengaluru", "lat": 13.2386, "lon": 77.6744, "img": "static/images/economy_trade.jpg", "facts": "Kempegowda International Airport (Devanahalli); Aerospace Park, Foxconn electronics & silk/horticulture hub."},
    {"name": "Ramanagara", "hq": "Ramanagara", "division": "Bengaluru", "lat": 12.7209, "lon": 77.2799, "img": "static/images/economy_trade.jpg", "facts": "Silk City (Reshme Nagara, Asia's largest cocoon market); Closepet granites & Ramadevarabetta Vulture Sanctuary."},
    {"name": "Kolar", "hq": "Kolar", "division": "Bengaluru", "lat": 13.1367, "lon": 78.1291, "img": "static/images/economy_trade.jpg", "facts": "Land of Gold (KGF); KC Valley water recharge project, leading milk and tomato producing district."},
    {"name": "Chikkaballapura", "hq": "Chikkaballapura", "division": "Bengaluru", "lat": 13.4325, "lon": 77.7275, "img": "static/images/karnataka_vidhana.jpg", "facts": "Birthplace of Sir M. Visvesvaraya (Muddenahalli); Nandi Hills."},
    {"name": "Tumakuru", "hq": "Tumakuru", "division": "Bengaluru", "lat": 13.3379, "lon": 77.1010, "img": "static/images/microchip_semiconductor.jpg", "facts": "Kalpataru Nadu (Coconut land); Pavagada Mega Solar Park (2,050 MW) & industrial corridor."},
    {"name": "Shivamogga", "hq": "Shivamogga", "division": "Bengaluru", "lat": 13.9299, "lon": 75.5681, "img": "static/images/dam_linganamakki.jpg", "facts": "Gateway of Malnad; Jog Falls (Sharavathi river), Linganamakki Dam, Kuvempu's Kuppalli."},
    {"name": "Chitradurga", "hq": "Chitradurga", "division": "Bengaluru", "lat": 14.2251, "lon": 76.3980, "img": "static/images/space_rocket.jpg", "facts": "Fort City (Kallina Kote); Challakere Science City (ISRO, DRDO ATR, BARC, IISc) & Vani Vilasa Sagara."},
    {"name": "Davanagere", "hq": "Davanagere", "division": "Bengaluru", "lat": 14.4644, "lon": 75.9218, "img": "static/images/economy_trade.jpg", "facts": "Manchester of Karnataka textile cluster on NH-48; Davanagere Benne Dosa & Tungabhadra basin."},
    {"name": "Mysuru", "hq": "Mysuru", "division": "Mysuru", "lat": 12.2958, "lon": 76.6394, "img": "static/images/karnataka_vidhana.jpg", "facts": "Heritage Capital of Karnataka on Cauvery basin; Mysuru Palace, Chamundi Hill & Nanjangud Rasabale GI tag."},
    {"name": "Mandya", "hq": "Mandya", "division": "Mysuru", "lat": 12.5218, "lon": 76.8951, "img": "static/images/dam_cauvery_krs.jpg", "facts": "Sugar City (Sakkare Nadu); KRS Dam, Ranganathittu Bird Sanctuary (Ramsar) & Shivanasamudra Falls."},
    {"name": "Hassan", "hq": "Hassan", "division": "Mysuru", "lat": 13.0033, "lon": 76.1004, "img": "static/images/space_rocket.jpg", "facts": "ISRO Master Control Facility & UNESCO Hoysala temples (Belur-Halebidu); Gorur Dam."},
    {"name": "Chikkamagaluru", "hq": "Chikkamagaluru", "division": "Mysuru", "lat": 13.3153, "lon": 75.7754, "img": "static/images/karnataka_vidhana.jpg", "facts": "Coffee Land of India; Mullayanagiri (highest peak in Karnataka, 1,930 m), Kudremukh & Bhadra Reserve."},
    {"name": "Kodagu", "hq": "Madikeri", "division": "Mysuru", "lat": 12.4244, "lon": 75.7382, "img": "static/images/dam_cauvery_krs.jpg", "facts": "Kashmir of Karnataka; birthplace of River Cauvery at Talakaveri in Brahmagiri WLS; coffee & pepper."},
    {"name": "Dakshina Kannada", "hq": "Mangaluru", "division": "Mysuru", "lat": 12.9141, "lon": 74.8560, "img": "static/images/warship_naval.jpg", "facts": "Cradle of Indian Banking; New Mangalore Port Authority (NMPA), ISPRL strategic reserves & Netravati mouth."},
    {"name": "Udupi", "hq": "Udupi", "division": "Mysuru", "lat": 13.3409, "lon": 74.7421, "img": "static/species/olive_ridley.jpg", "facts": "Coast Guard Operation Olivia & St. Mary's Island columnar basaltic lava geological monument."},
    {"name": "Chamarajanagar", "hq": "Chamarajanagar", "division": "Mysuru", "lat": 11.9261, "lon": 76.9437, "img": "static/species/bengal_tiger.jpg", "facts": "Southernmost district; Bandipur Tiger Reserve, BRT Tiger Reserve & Male Mahadeshwara Hills."},
    {"name": "Belagavi", "hq": "Belagavi", "division": "Belagavi", "lat": 15.8497, "lon": 74.4977, "img": "static/images/dam_almatti.jpg", "facts": "Second capital (Suvarna Vidhana Soudha winter session); Kittur Rani Chennamma legacy & Hidkal Dam."},
    {"name": "Bagalkote", "hq": "Bagalkote", "division": "Belagavi", "lat": 16.1817, "lon": 75.6958, "img": "static/images/dam_almatti.jpg", "facts": "Cradle of temple architecture; Badami cave temples, Aihole & Pattadakal UNESCO World Heritage Sites."},
    {"name": "Vijayapura", "hq": "Vijayapura", "division": "Belagavi", "lat": 16.8302, "lon": 75.7100, "img": "static/images/dam_almatti.jpg", "facts": "Adil Shahi heritage; Gol Gumbaz (whispering gallery) & Almatti Dam on River Krishna."},
    {"name": "Dharwad", "hq": "Dharwad", "division": "Belagavi", "lat": 15.4589, "lon": 75.0078, "img": "static/images/karnataka_vidhana.jpg", "facts": "Cultural & educational capital; Dharwad Peda, IIT Dharwad & Hubballi-Dharwad urban corridor."},
    {"name": "Gadag", "hq": "Gadag-Betageri", "division": "Belagavi", "lat": 15.4325, "lon": 75.6339, "img": "static/images/space_rocket.jpg", "facts": "First Co-operative movement in Asia (Kanaginahal); Kappatagudda wind belt & Western Chalukya temples."},
    {"name": "Haveri", "hq": "Haveri", "division": "Belagavi", "lat": 14.7953, "lon": 75.4022, "img": "static/images/karnataka_vidhana.jpg", "facts": "Byadagi Chilli GI tag, Ranebennur Blackbuck Sanctuary & Santa Shishunala Sharifa shrine."},
    {"name": "Uttara Kannada", "hq": "Karwar", "division": "Belagavi", "lat": 14.8185, "lon": 74.1303, "img": "static/images/warship_naval.jpg", "facts": "Project Seabird (INS Kadamba), Kaiga Atomic Power Station, Supa Dam & Kali Tiger Reserve."},
    {"name": "Ballari", "hq": "Ballari", "division": "Kalaburagi", "lat": 15.1394, "lon": 76.9214, "img": "static/images/microchip_semiconductor.jpg", "facts": "Iron ore & manganese belt; historical fort & Daroji Sloth Bear Sanctuary."},
    {"name": "Vijayanagara", "hq": "Hosapete", "division": "Kalaburagi", "lat": 15.2689, "lon": 76.3909, "img": "static/images/dam_tungabhadra.jpg", "facts": "31st District of Karnataka (carved from Ballari); UNESCO World Heritage Hampi & Tungabhadra Dam."},
    {"name": "Koppal", "hq": "Koppal", "division": "Kalaburagi", "lat": 15.3475, "lon": 76.1558, "img": "static/images/karnataka_vidhana.jpg", "facts": "Kinhal toys GI tag, Koppal Toy Cluster & Anegundi (Kishkindha) on Tungabhadra."},
    {"name": "Raichur", "hq": "Raichur", "division": "Kalaburagi", "lat": 16.2076, "lon": 77.3463, "img": "static/images/supercomputer.jpg", "facts": "Raichur Doab (between Krishna & Tungabhadra) & Hutti active primary gold mine."},
    {"name": "Kalaburagi", "hq": "Kalaburagi", "division": "Kalaburagi", "lat": 17.3297, "lon": 76.8343, "img": "static/images/karnataka_vidhana.jpg", "facts": "KKRDB HQ (Article 371-J), Gulbarga Tur Dal GI tag, Bahmani capital & Central University."},
    {"name": "Yadgir", "hq": "Yadgir", "division": "Kalaburagi", "lat": 16.7628, "lon": 77.1378, "img": "static/images/karnataka_vidhana.jpg", "facts": "Gogi uranium deposits, Shorapur Sansthana & Krishna–Bhima river confluence."},
    {"name": "Bidar", "hq": "Bidar", "division": "Kalaburagi", "lat": 17.9104, "lon": 77.5199, "img": "static/images/karnataka_vidhana.jpg", "facts": "Bidriware craft GI tag, Karez underground aqueduct, Mahmud Gawan Madrasa & Gurudwara Nanak Jhira."}
]

KARNATAKA_RIVERS_DAMS = [
    {"name": "Krishna Raja Sagara (KRS) Dam", "river": "Cauvery River", "lat": 12.427, "lon": 76.573, "district": "Mandya", "capacity": "49.45 TMC", "engineer": "Sir M. Visvesvaraya (1932)", "image": "static/images/dam_cauvery_krs.jpg", "facts": "Built by Sir M. Visvesvaraya under Nalvadi Krishnaraja Wadiyar (1932); drinking water lifeline for Bengaluru, Mysuru & Mandya monitored by CWRC."},
    {"name": "Almatti Dam (Lal Bahadur Shastri Sagara)", "river": "Krishna River", "lat": 16.331, "lon": 75.887, "district": "Vijayapura/Bagalkote", "capacity": "123.08 TMC", "engineer": "Upper Krishna Project", "image": "static/images/dam_almatti.jpg", "facts": "Main Upper Krishna Project (UKP) reservoir monitored under KWDT-II award; irrigation lifeline of Northern Karnataka."},
    {"name": "Tungabhadra Dam (Pampa Sagara)", "river": "Tungabhadra River", "lat": 15.258, "lon": 76.339, "district": "Vijayanagara (Hosapete)", "capacity": "105.78 TMC", "engineer": "Inter-State Board (Karnataka & AP)", "image": "static/images/dam_tungabhadra.jpg", "facts": "Interstate project with Andhra Pradesh; vital irrigation across Ballari, Raichur, Koppal & Andhra Pradesh."},
    {"name": "Linganamakki Dam", "river": "Sharavathi River", "lat": 14.179, "lon": 74.839, "district": "Shivamogga (Sagara)", "capacity": "151.75 TMC", "engineer": "KPCL", "image": "static/images/dam_linganamakki.jpg", "facts": "Largest capacity hydroelectric reservoir in Karnataka; feeds Mahatma Gandhi Hydroelectric Project near Jog Falls."},
    {"name": "Supa Dam", "river": "Kali River", "lat": 15.275, "lon": 74.536, "district": "Uttara Kannada (Joida)", "capacity": "147.5 TMC", "engineer": "KPCL", "image": "static/images/dam_linganamakki.jpg", "facts": "Highest concrete gravity dam in Karnataka (101 m) powering Kali Hydroelectric Project."},
    {"name": "Gorur Dam (Hemavathi Reservoir)", "river": "Hemavathi River", "lat": 12.871, "lon": 76.054, "district": "Hassan", "capacity": "37.1 TMC", "engineer": "Irrigation Dept", "image": "static/images/dam_cauvery_krs.jpg", "facts": "Constructed across River Hemavathi (Cauvery tributary); irrigates Hassan, Tumakuru & Mandya."},
    {"name": "Kabini Dam", "river": "Kabini River", "lat": 11.970, "lon": 76.350, "district": "Mysuru", "capacity": "19.52 TMC", "engineer": "Irrigation Dept", "image": "static/images/dam_cauvery_krs.jpg", "facts": "Located near HD Kote; crucial drinking water supply for Bengaluru & Mysuru with rich Bandipur–Nagarahole wildlife catchment."},
    {"name": "Vani Vilasa Sagara (Mari Kanive)", "river": "Vedavathi River", "lat": 13.980, "lon": 76.470, "district": "Chitradurga", "capacity": "30.42 TMC", "engineer": "Mysore Royalty (1907)", "image": "static/images/dam_tungabhadra.jpg", "facts": "Oldest modern dam in Karnataka (1907); built by Mysore royalty across River Vedavathi before independence."}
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

# Comprehensive East-Flowing vs West-Flowing Rivers of India & Karnataka
RIVERS_EAST_WEST_CATALOG = [
    # ==================================================================
    # INDIA — EAST-FLOWING RIVERS (Bay of Bengal / Deltas)
    # ==================================================================
    {
        "id": "riv_ind_ganga",
        "name": "Ganga River System",
        "region": "India",
        "flow_direction": "East-Flowing",
        "drainage": "Bay of Bengal (World's Largest Delta — Sundarbans)",
        "length_km": "2,525 km",
        "origin": "Gangotri Glacier (Gaumukh, Uttarakhand; Bhagirathi + Alaknanda meet at Devprayag)",
        "mouth": "Bay of Bengal (Meghna Estuary / Sundarbans, WB–Bangladesh)",
        "tributaries": "Left: Ramganga, Gomti, Ghaghara, Gandak, Kosi, Mahananda · Right: Yamuna, Son, Punpun",
        "dams": "Tehri Dam (Bhagirathi), Farakka Barrage",
        "speciality": (
            "India's longest & largest river basin (~26% landmass); Declared National River (2008); forms Prayagraj Triveni Sangam; "
            "hosts National Waterway-1 (Haldia–Prayagraj) and Endangered National Aquatic Animal (Gangetic River Dolphin)."
        ),
        "pyq_tag": "UPSC Prelims · Panch Prayag & Left/Right Tributary Sequence",
        "color": "#2563eb",
        "weight": 5,
        "coords": [
            [30.99, 78.94], [30.14, 78.60], [29.95, 78.16], [26.45, 80.33],
            [25.43, 81.85], [25.32, 82.97], [25.60, 85.14], [25.25, 87.00],
            [24.80, 87.92], [22.57, 88.36], [21.65, 88.80],
        ],
        "quick_mcq": {
            "q": "With reference to Panch Prayag confluences of the Ganga basin, which pair matches river Alaknanda's confluence accurately?",
            "options": [
                "Devprayag — Bhagirathi meets Alaknanda",
                "Rudraprayag — Pindar meets Alaknanda",
                "Karnaprayag — Mandakini meets Alaknanda",
                "Vishnuprayag — Nandakini meets Alaknanda",
            ],
            "ans": 0,
            "exp": "Devprayag = Bhagirathi + Alaknanda (becomes Ganga); Rudraprayag = Mandakini + Alaknanda; Karnaprayag = Pindar + Alaknanda; Vishnuprayag = Dhauliganga + Alaknanda.",
        },
    },
    {
        "id": "riv_ind_brahmaputra",
        "name": "Brahmaputra (Yarlung Tsangpo–Siang–Jamuna)",
        "region": "India",
        "flow_direction": "East-Flowing",
        "drainage": "Bay of Bengal (joins Ganga/Padma as Meghna)",
        "length_km": "2,900 km (916 km in India)",
        "origin": "Chemayungdung / Angsi Glacier (Kailash Range, Tibet)",
        "mouth": "Bay of Bengal via Sundarbans / Meghna Delta",
        "tributaries": "Subansiri, Kameng, Manas, Sankosh, Teesta (Right) · Dibang, Lohit, Dhansiri, Kopili (Left)",
        "dams": "Subansiri Lower Hydro Project, Ranganadi, Bogibeel Rail-Road Bridge",
        "speciality": (
            "Classic **Antecedent Himalayan River** taking a sharp syntaxial bend ('U-turn') around Namcha Barwa into Arunachal Pradesh (Siang gorge); "
            "widely braided Assam channel hosting **Majuli** (world's largest river island); highest sediment load in India."
        ),
        "pyq_tag": "UPSC PYQ · Antecedent River, Majuli Island & Tributaries (Teesta/Manas)",
        "color": "#1d4ed8",
        "weight": 5,
        "coords": [
            [29.30, 88.80], [29.60, 94.90], [28.07, 95.33], [27.47, 94.91],
            [26.95, 94.16], [26.18, 91.75], [26.02, 89.98], [23.80, 89.80], [22.10, 90.65],
        ],
        "quick_mcq": {
            "q": "At which eastern Himalayan mountain peak does the Tsangpo take a sharp hairpin U-turn to carve the Dihang Gorge into Arunachal Pradesh?",
            "options": ["Nanga Parbat", "Kanchenjunga", "Namcha Barwa", "Kamet"],
            "ans": 2,
            "exp": "Brahmaputra flows east across Tibet before swinging south around Namcha Barwa (7,782 m eastern syntaxis) to enter India as the Siang/Dihang.",
        },
    },
    {
        "id": "riv_ind_godavari",
        "name": "Godavari (Dakshin Ganga / Vridha Ganga)",
        "region": "India",
        "flow_direction": "East-Flowing",
        "drainage": "Bay of Bengal (Kakinada–Konasema Delta & Coringa Mangroves)",
        "length_km": "1,465 km",
        "origin": "Trimbakeshwar (Brahmagiri Hill, Nashik District, Maharashtra)",
        "mouth": "Bay of Bengal (East Godavari / Coringa Delta, Andhra Pradesh)",
        "tributaries": "Left: Purna, Pranhita (Wardha+Wainganga+Penganga), Indravati, Sabari · Right: Manjra (passes Bidar, Karnataka)",
        "dams": "Polavaram Project, Kaleshwaram Lift, Jayakwadi (Paithan), Sriram Sagar",
        "speciality": (
            "**Largest Peninsular river of India** (~10% of India's geographic area), nicknamed *Dakshin Ganga* due to basin size & antiquity; "
            "Godavari–Krishna Polavaram link; Manjra tributary touches Bidar plateau (Karnataka); **Coringa Wildlife Sanctuary** mangroves lie at its delta."
        ),
        "pyq_tag": "UPSC Prelims 2015 & 2023 · Pranhita, Indravati, Sabari Tributaries",
        "color": "#2563eb",
        "weight": 5,
        "coords": [
            [19.93, 73.53], [19.55, 75.38], [18.98, 77.31], [18.75, 79.44],
            [17.67, 80.89], [17.00, 81.78], [16.75, 82.30],
        ],
        "quick_mcq": {
            "q": "Which of the following are true tributaries of River Godavari? (UPSC PYQ)\n1. Indravati\n2. Pranhita\n3. Vamsadhara\n4. Pennar",
            "options": ["1 and 2 only", "2 and 3 only", "1, 2 and 4 only", "1, 2, 3 and 4"],
            "ans": 0,
            "exp": "Indravati, Pranhita, Sabari, Manjra & Purna are Godavari tributaries; Vamsadhara & Pennar are independent East-flowing coastal rivers.",
        },
    },
    {
        "id": "riv_ind_mahanadi",
        "name": "Mahanadi River",
        "region": "India",
        "flow_direction": "East-Flowing",
        "drainage": "Bay of Bengal (Cuttack–Paradip Delta, Odisha)",
        "length_km": "851 km",
        "origin": "Sihawa Highlands (Dhamtari District, Chhattisgarh)",
        "mouth": "Bay of Bengal (False Point / Paradip, Odisha; beside Bhitarkanika & Chilika)",
        "tributaries": "Seonath, Hasdeo, Mand, Ib (Left) · Ong, Jonk, Tel (Right)",
        "dams": "Hirakud Dam (World's longest earthen dam — 25.8 km total with dykes)",
        "speciality": (
            "Forms Chhattisgarh's fertile saucer-shaped 'Rice Bowl' plain before cutting the Satkosia Gorge in Odisha; "
            "anchored by **Hirakud Dam** and bordered southward by Asia's largest brackish lagoon (**Chilika Lake**)."
        ),
        "pyq_tag": "UPSC Prelims · Hasdeo, Ong, Tel Tributaries & Satkosia Tiger Gorge",
        "color": "#3b82f6",
        "weight": 4,
        "coords": [
            [20.28, 81.95], [21.30, 82.65], [21.52, 83.87], [20.53, 84.88],
            [20.47, 85.88], [20.30, 86.65],
        ],
        "quick_mcq": {
            "q": "Between Chhattisgarh and Odisha, River Mahanadi cuts through which famous Eastern Ghats canyon–tiger reserve before forming its delta?",
            "options": ["Nagarjunasagar Gorge", "Satkosia Gorge", "Papikonda Gorge", "Gandikota Gorge"],
            "ans": 1,
            "exp": "Mahanadi carves the 22-km Satkosia Gorge (Odisha) before entering coastal plains at Cuttack (whereas Gandikota is on Pennar and Papikonda is on Godavari).",
        },
    },
    {
        "id": "riv_ind_krishna",
        "name": "Krishna River",
        "region": "India",
        "flow_direction": "East-Flowing",
        "drainage": "Bay of Bengal (Hamsaladeevi / Krishna Delta, Andhra Pradesh)",
        "length_km": "1,400 km",
        "origin": "Mahabaleshwar (Western Ghats, Satara District, Maharashtra)",
        "mouth": "Bay of Bengal (Diviseema, Andhra Pradesh)",
        "tributaries": "Right: Koyna, Panchganga, Dudhganga, Ghataprabha, Malaprabha, Tungabhadra · Left: Bhima, Musi, Munneru",
        "dams": "Almatti (Lal Bahadur Shastri), Narayanpur (Karnataka), Srisailam & Nagarjuna Sagar (TS/AP)",
        "speciality": (
            "**2nd largest East-flowing Peninsular river** spanning Maharashtra, Karnataka, Telangana & AP (27% in KA, ~44% catchment agricultural core); "
            "interstate sharing governed by **Bachawat (KWDT-I)** & **Brijesh Kumar (KWDT-II)** tribunals; Bhima + Tungabhadra bound Raichur Doab."
        ),
        "pyq_tag": "UPSC & KEA High Yield · KWDT-II, Almatti & Krishna-Bhima-TB Doab",
        "color": "#0369a1",
        "weight": 5,
        "coords": [
            [17.92, 73.66], [16.70, 74.30], [16.50, 74.85], [16.331, 75.887],
            [16.32, 76.58], [16.15, 77.30], [15.90, 78.23], [16.05, 78.90], [15.70, 80.80],
        ],
        "quick_mcq": {
            "q": "Which of the following is the ONLY major LEFT-BANK tributary of River Krishna flowing across northern Karnataka/Maharashtra plains?",
            "options": ["Ghataprabha", "Malaprabha", "Tungabhadra", "Bhima"],
            "ans": 3,
            "exp": "Looking downstream (eastward), Bhima (and Musi) join Krishna from the LEFT (north), while Koyna, Ghataprabha, Malaprabha & Tungabhadra join from the RIGHT (south).",
        },
    },
    {
        "id": "riv_ind_kaveri",
        "name": "Kaveri (Cauvery) River",
        "region": "India",
        "flow_direction": "East-Flowing",
        "drainage": "Bay of Bengal (Poompuhar / Kaveri Delta — Rice Bowl of South India)",
        "length_km": "800 km",
        "origin": "Talakaveri (Brahmagiri Hills, Kodagu District, Karnataka)",
        "mouth": "Bay of Bengal (Poompuhar, Mayiladuthurai District, Tamil Nadu)",
        "tributaries": "Left: Harangi, Hemavathi, Shimsha, Arkavathy · Right: Lakshmana Tirtha, Kabini, Suvarnavathi, Bhavani, Noyyal, Amaravati",
        "dams": "KRS Dam (Mandya), Kabini, Mettur Dam (TN), Grand Anicut (Kallanai — Chola era)",
        "speciality": (
            "**Most perennial Peninsular river** because its upper Kodagu catchment receives SW Monsoon (Jun–Sep) and its lower Tamil Nadu basin receives NE Retreating Monsoon (Oct–Dec); "
            "Kallanai (Grand Anicut) by Karikala Chola (~2nd century CE) is among the world's oldest active diversion dams."
        ),
        "pyq_tag": "UPSC Prelims PYQ · Dual Monsoon Perenniality & Mekedatu/CWMA",
        "color": "#0284c7",
        "weight": 5,
        "coords": [
            [12.38, 75.49], [12.37, 75.74], [12.45, 75.96], [12.55, 76.25],
            [12.427, 76.573], [12.42, 76.69], [12.30, 77.17], [12.25, 77.45],
            [12.05, 77.75], [11.80, 77.80], [10.83, 78.69], [11.14, 79.85],
        ],
        "quick_mcq": {
            "q": "Why does River Kaveri carry water more consistently throughout the year than Godavari or Krishna?",
            "options": [
                "It originates in high Himalayan permanent glaciers",
                "Its upper Karnataka catchment gets SW Monsoon rain while its lower TN basin gets NE Monsoon rain",
                "It flows westward into the Arabian Sea without evaporation",
                "It receives subterranean permafrost snowmelt from Ladakh",
            ],
            "ans": 1,
            "exp": "Upper basin (Kodagu/Western Ghats) catches summer SW Monsoon while lower basin (Tamil Nadu) catches winter NE Monsoon, keeping Kaveri nearly perennial.",
        },
    },

    # ==================================================================
    # INDIA — WEST-FLOWING RIVERS (Arabian Sea / Estuaries / Rift / Inland)
    # ==================================================================
    {
        "id": "riv_ind_indus",
        "name": "Indus (Sindhu) River",
        "region": "India",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (near Karachi Delta after flowing West/South-West)",
        "length_km": "2,880 km (1,114 km in India)",
        "origin": "Bokhar Chu Glacier near Lake Mansarovar (Kailash Range, Tibet)",
        "mouth": "Arabian Sea (Sindh Coast)",
        "tributaries": "Zaskar, Shyok, Nubra (Ladakh) + Panjnad (Jhelum, Chenab, Ravi, Beas, Sutlej)",
        "dams": "Nimoo Bazgo, Chutak, Kishanganga (Jhelum), Baglihar & Ratle (Chenab), Bhakra (Sutlej)",
        "speciality": (
            "**Antecedent Himalayan River** cutting one of Earth's deepest gorges (~5,200 m near Nanga Parbat); flows northwest strictly between "
            "Ladakh and Zaskar ranges in India; Panjnad waters divided with Pakistan under the **1960 Indus Waters Treaty** (Western vs Eastern rivers)."
        ),
        "pyq_tag": "UPSC PYQ 2021 · Panjnad Confluence & Shyok-Nubra Siachen Drainage",
        "color": "#10b981",
        "weight": 5,
        "coords": [
            [31.80, 80.10], [33.15, 78.75], [34.15, 77.57], [34.55, 76.10],
            [35.42, 74.60], [33.90, 72.30], [31.00, 70.90], [27.70, 68.85], [24.00, 67.50],
        ],
        "quick_mcq": {
            "q": "Under the Indus Waters Treaty (1960), exclusive unrestricted consumptive rights over which THREE rivers belong to India?",
            "options": [
                "Indus, Jhelum, Chenab",
                "Ravi, Beas, Sutlej",
                "Jhelum, Chenab, Sutlej",
                "Indus, Beas, Ravi",
            ],
            "ans": 1,
            "exp": "Eastern Rivers — Ravi, Beas & Sutlej — are allocated exclusively to India; Western Rivers (Indus, Jhelum, Chenab) allow India run-of-the-river hydro & non-consumptive use.",
        },
    },
    {
        "id": "riv_ind_narmada",
        "name": "Narmada River (Rift Valley West)",
        "region": "India",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Gulf of Khambhat — Steep Estuary, NO Delta)",
        "length_km": "1,312 km",
        "origin": "Amarkantak Plateau (Maikal Range, Anuppur, Madhya Pradesh)",
        "mouth": "Gulf of Khambhat near Bharuch, Gujarat (Arabian Sea)",
        "tributaries": "Tawa, Hiran, Barna, Shakkar, Kolar, Orsang (short swift trellis tributaries)",
        "dams": "Sardar Sarovar (Gujarat), Indira Sagar, Omkareshwar, Bargi (MP)",
        "speciality": (
            "**Largest West-flowing Peninsular river**; flows straight westward inside a tectonic **Rift Valley (Graben)** wedged between "
            "Vindhya Range (North) and Satpura Range (South); carves **Dhuandhar Falls** at Bhedaghat Marble Rocks and forms a tidal **Estuary** (no delta)."
        ),
        "pyq_tag": "UPSC Prelims Classic · Why Narmada Forms Estuary Not Delta (Rift + Hard Rocks)",
        "color": "#059669",
        "weight": 5,
        "coords": [
            [22.67, 81.75], [23.12, 79.80], [22.75, 77.72], [22.25, 76.15],
            [22.05, 74.90], [21.83, 73.74], [21.65, 72.70],
        ],
        "quick_mcq": {
            "q": "Which of the following explains why River Narmada does NOT form a broad delta before entering the Arabian Sea? (UPSC PYQ)",
            "options": [
                "It flows through a hard-rock Rift Valley carrying negligible silt to a high-tidal steep continental shelf coast",
                "It freezes completely before reaching Gujarat",
                "Its flow stops mid-way inside Thar Desert dunes",
                "It drains first into Chilika brackish lagoon",
            ],
            "ans": 0,
            "exp": "Confined inside the hard crystalline Vindhya–Satpura rift trough and meeting steep tidal Gulf of Khambhat waters, Narmada builds an estuary rather than a delta.",
        },
    },
    {
        "id": "riv_ind_tapti",
        "name": "Tapti (Tapi) River",
        "region": "India",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Gulf of Khambhat near Surat — Estuary)",
        "length_km": "724 km",
        "origin": "Multai Reserve Forest (Betul Plateau, Satpura Range, MP)",
        "mouth": "Gulf of Khambhat near Surat, Gujarat (Arabian Sea)",
        "tributaries": "Purna, Girna, Panjhra, Aner, Betul",
        "dams": "Ukai Dam, Kakrapar Weir (Gujarat), Hatnur Dam",
        "speciality": (
            "India's **2nd largest West-flowing Peninsular Rift Valley river**, running parallel & south of the Satpura Range while **Ajanta–Satmala–Gawilgarh** hills flank its south; "
            "passes Melghat Tiger Reserve and Surat diamond/textile industrial belt before forming a tidal estuary."
        ),
        "pyq_tag": "UPSC Prelims Map Sequence · North-to-South: Vindhya–Narmada–Satpura–Tapi–Ajanta",
        "color": "#10b981",
        "weight": 4,
        "coords": [
            [21.77, 78.26], [21.18, 76.50], [21.05, 75.56], [21.25, 73.58], [21.15, 72.70],
        ],
        "quick_mcq": {
            "q": "Arrange the following physiographic features from NORTH to SOUTH accurately:\nVindhyas, Narmada, Satpura, Tapti",
            "options": [
                "Vindhyas -> Narmada -> Satpura -> Tapti",
                "Satpura -> Narmada -> Vindhyas -> Tapti",
                "Narmada -> Tapti -> Vindhyas -> Satpura",
                "Vindhyas -> Satpura -> Tapti -> Narmada",
            ],
            "ans": 0,
            "exp": "Going North to South across Central India: Vindhya Range -> Narmada Rift Valley -> Satpura Horst Block -> Tapti Rift Valley -> Ajanta Range.",
        },
    },
    {
        "id": "riv_ind_mahi",
        "name": "Mahi River (Crosses Tropic of Cancer Twice)",
        "region": "India",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Gulf of Khambhat Estuary, Gujarat)",
        "length_km": "583 km",
        "origin": "Minda Village (Sardarpur, Vindhya Range, Dhar District, MP)",
        "mouth": "Gulf of Khambhat (Arabian Sea)",
        "tributaries": "Som, Jakham, Anas, Panam",
        "dams": "Mahi Bajaj Sagar Dam (Banswara), Kadana Dam (Gujarat)",
        "speciality": (
            "**Famous NCERT / UPSC Prelims fact:** Mahi is the **only river in India (and the world)** to cut the **Tropic of Cancer (23.5° N) TWICE** — "
            "flowing first northward into Rajasthan's Vagad/Banswara, then looping southwest across Gujarat into Gulf of Khambhat!"
        ),
        "pyq_tag": "UPSC / KEA Must-Know · Only River Crossing Tropic of Cancer Twice",
        "color": "#0d9488",
        "weight": 4,
        "coords": [
            [22.60, 74.95], [23.60, 74.45], [23.85, 74.10], [23.10, 73.60], [22.25, 72.65],
        ],
        "quick_mcq": {
            "q": "Which Indian West-flowing river cuts across the Tropic of Cancer (23°30' N) twice during its arched loop?",
            "options": ["Sabarmati River", "Luni River", "Mahi River", "Periyar River"],
            "ans": 2,
            "exp": "Originating in MP, Mahi flows north into Rajasthan crossing 23.5°N once, then loops southwest across Gujarat crossing it a second time into Khambhat.",
        },
    },
    {
        "id": "riv_ind_luni",
        "name": "Luni & Sabarmati (Arid West & Inland Basin)",
        "region": "India",
        "flow_direction": "West-Flowing",
        "drainage": "Inland Endorheic (Luni vanishes into Marsh of Rann of Kutch)",
        "length_km": "Luni: 495 km · Sabarmati: 371 km",
        "origin": "Luni: Naga Hills near Pushkar/Ajmer (Aravallis) · Sabarmati: Dhebar Lake (Aravallis, Udaipur)",
        "mouth": "Luni: Disappears inside Great Rann of Kutch · Sabarmati: Gulf of Khambhat",
        "tributaries": "Jawai, Sukri, Bandi, Sagi (Luni) · Wakal, Hathmati, Watrak (Sabarmati)",
        "dams": "Dantiwada (Banas) · Dharoi Dam (Sabarmati) · Jaswant Sagar (Luni)",
        "speciality": (
            "**Luni ('Lavanavati' / Salt River)** is Rajasthan–Thar Desert's largest ephemeral river: its water tastes fresh till **Balotra** (Barmer), "
            "turns brackish downstream from saline desert flats, and never reaches the open ocean (**Inland Drainage** into Rann of Kutch)."
        ),
        "pyq_tag": "UPSC Prelims PYQ · Ephemeral Inland Drainage (Luni & Rann of Kutch)",
        "color": "#d97706",
        "weight": 4,
        "coords": [
            [26.48, 74.55], [26.10, 73.60], [25.82, 72.24], [24.90, 71.70], [24.20, 71.05],
        ],
        "quick_mcq": {
            "q": "With reference to Indian rivers, which statement accurately identifies River Luni? (UPSC PYQ)",
            "options": [
                "It drains directly into the Bay of Bengal via Chambal",
                "It is the largest ephemeral West-flowing inland river disappearing into the marshes of the Rann of Kutch",
                "It cuts a perennial Himalayan glacier gorge near Leh",
                "It flows strictly through Karnataka's Malnad forests",
            ],
            "ans": 1,
            "exp": "Luni flows west of the Aravallis through Rajasthan, stays fresh upstream of Balotra, turns saline, and terminates in the Rann of Kutch marshlands (never meeting the sea directly).",
        },
    },
    {
        "id": "riv_ind_periyar",
        "name": "Periyar River (Lifeline of Kerala)",
        "region": "India",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Vembanad Ramsar Lagoon / Kochi Estuary)",
        "length_km": "244 km",
        "origin": "Sivagiri Hills (Sundaramala, Western Ghats, near Tamil Nadu border)",
        "mouth": "Vembanad Lake & Kodungallur / Kochi Backwaters (Arabian Sea)",
        "tributaries": "Muthirapuzha, Mullayar, Cheruthoni, Perinjankutti, Edamala",
        "dams": "Idukki Double-Curvature Arch Dam, Mullaperiyar Dam",
        "speciality": (
            "**Longest river of Kerala** powering **Idukki Arch Dam** (India's iconic parabolic concrete arch dam); nurtures **Periyar Tiger Reserve** & "
            "feeds the Vembanad-Kol Ramsar backwater system; subject of the inter-state **Mullaperiyar Dam** dispute (Kerala & Tamil Nadu)."
        ),
        "pyq_tag": "UPSC Geo & IR/Federal · Idukki Arch Dam & Mullaperiyar Dispute",
        "color": "#14b8a6",
        "weight": 4,
        "coords": [
            [9.45, 77.25], [9.84, 76.97], [10.09, 76.62], [10.12, 76.35], [10.18, 76.17],
        ],
        "quick_mcq": {
            "q": "Which river sustains both the Idukki double-curvature arch hydroelectric dam and Kerala's Periyar Tiger Reserve?",
            "options": ["Bharathappuzha", "Periyar River", "Pamba River", "Chaliyar River"],
            "ans": 1,
            "exp": "Periyar (244 km) is Kerala's longest river, feeding Idukki Arch Dam, Mullaperiyar Reservoir, Periyar Tiger Reserve, and Kochi's Vembanad backwaters.",
        },
    },

    # ==================================================================
    # KARNATAKA — EAST-FLOWING RIVERS (Bay of Bengal Drainage)
    # ==================================================================
    {
        "id": "riv_ka_cauvery_shiva",
        "name": "Cauvery (Karnataka Stretch & Shivanasamudra)",
        "region": "Karnataka",
        "flow_direction": "East-Flowing",
        "drainage": "East into Bay of Bengal (via KRS, Srirangapatna & Mekedatu)",
        "length_km": "320 km in Karnataka (of 800 km total)",
        "origin": "Talakaveri (Brahmagiri Hills, Kodagu, Western Ghats)",
        "mouth": "Exits Karnataka past Mekedatu/Hogenakkal -> Tamil Nadu -> Bay of Bengal",
        "tributaries": "Harangi, Hemavathi, Shimsha, Arkavathy (North/Left) · Kabini, Lakshmana Tirtha, Suvarnavathi (South/Right)",
        "dams": "KRS (1932, Sir MV), Harangi, Hemavathi (Gorur), Kabini Dam, Mekedatu balancing proposal",
        "speciality": (
            "Creates **3 famous river islands** inside Karnataka/border: Srirangapatna, **Shivanasamudra** (twin waterfalls *Gaganachukki* & *Bharachukki*; "
            "Asia's 1st major hydro project 1902 supplying KGF!), & Shivasamudra-Ranganathittu Ramsar biodiversity islands."
        ),
        "pyq_tag": "KEA / KPSC Evergreen · Talakaveri -> Srirangapatna -> Shivanasamudra -> Mekedatu",
        "color": "#0284c7",
        "weight": 5,
        "coords": [
            [12.38, 75.49], [12.37, 75.74], [12.45, 75.96], [12.427, 76.573],
            [12.42, 76.69], [12.29, 77.17], [12.26, 77.45],
        ],
        "quick_mcq": {
            "q": "Asia's first major hydroelectric power station (1902, originally built to power Kolar Gold Fields) stands at which Karnataka waterfall on River Kaveri?",
            "options": [
                "Jog Falls on Sharavathi",
                "Shivanasamudra Falls (Bluff)",
                "Gokak Falls on Ghataprabha",
                "Unchalli Falls on Aghanashini",
            ],
            "ans": 1,
            "exp": "Commissioned in 1902 by the Mysore State under Diwan Seshadri Iyer / Capt. A.J. de Lotbiniere, Shivanasamudra Hydro Plant transmitted power 147 km to KGF.",
        },
    },
    {
        "id": "riv_ka_tungabhadra",
        "name": "Tungabhadra River (Tunga + Bhadra Confluence)",
        "region": "Karnataka",
        "flow_direction": "East-Flowing",
        "drainage": "Joins East-flowing Krishna near Kurnool -> Bay of Bengal",
        "length_km": "531 km",
        "origin": "Tunga & Bhadra both rise at Gangamoola (Varaha Parvata, Kudremukh, Chikkamagaluru) -> unite at Koodli (Shivamogga)",
        "mouth": "Sangameswaram (joins River Krishna in Andhra Pradesh)",
        "tributaries": "Varada (Left) · Hagari / Vedavathi (Right — Vani Vilasa Sagara oldest 1907 dam!)",
        "dams": "Tungabhadra Dam / Pampa Sagara (Hosapete), Bhadra Dam (Lakkavalli), Tunga Anicut (Gajanur)",
        "speciality": (
            "**Cultural & Strategic Spine of Karnataka:** Twin streams Tunga & Bhadra join at **Koodli** (Shivamogga); flows past UNESCO **Hampi** (ancient Vijayanagara capital), "
            "**Anegundi**, and combines with Krishna to cradle the fertile **Raichur Doab**; celebrated in Kannada proverb: *'Ganga snana, Tunga pana'*."
        ),
        "pyq_tag": "KEA High Yield · Koodli Sangam, Hampi, Raichur Doab & Vedavathi",
        "color": "#0ea5e9",
        "weight": 5,
        "coords": [
            [13.24, 75.18], [13.92, 75.56], [14.02, 75.68], [14.51, 75.80],
            [15.258, 76.339], [15.33, 76.46], [15.85, 77.35], [15.90, 78.23],
        ],
        "quick_mcq": {
            "q": "Rivers Tunga and Bhadra originate nearby at Gangamoola (Kudremukh) and unite to form River Tungabhadra at which place in Shivamogga?",
            "options": ["Sringeri", "Koodli", "Davanagere", "Kudalasangama"],
            "ans": 1,
            "exp": "Tunga + Bhadra unite at Koodli (Shivamogga); Kudalasangama (Bagalkote) is where Malaprabha joins Krishna!",
        },
    },
    {
        "id": "riv_ka_krishna_trio",
        "name": "Ghataprabha, Malaprabha & Bhima (North KA East-Flowing)",
        "region": "Karnataka",
        "flow_direction": "East-Flowing",
        "drainage": "Tributaries of East-flowing Krishna -> Bay of Bengal",
        "length_km": "Ghataprabha: 283 km · Malaprabha: 304 km",
        "origin": "Ghataprabha: Ramghat/Amboli (Sindhudurg) · Malaprabha: Kanakumbi (Khanapur, Belagavi)",
        "mouth": "Both join Krishna in Bagalkote (**Kudalasangama** for Malaprabha); Bhima meets Krishna in **Yadgir**",
        "tributaries": "Hiranyakeshi & Markandeya (Ghataprabha) · Bennihalla & Hirehalla (Malaprabha) · Kagini (Bhima)",
        "dams": "Hidkal Dam (Ghataprabha) · Navilutheertha / Renuka Sagara (Malaprabha) · Sonna Barrage (Bhima)",
        "speciality": (
            "**Ghataprabha** drops 52 m at **Gokak Falls** ('Niagara of Karnataka'); **Malaprabha** flows right past the Chalukyan UNESCO heritage trio — "
            "**Badami, Aihole & Pattadakal** — before joining Krishna at **Kudalasangama** (Basavanna's aikya shrine); **Kalasa–Banduri** aims to divert Mahadayi water into Malaprabha."
        ),
        "pyq_tag": "KEA / KPSC Mandatory · Kudalasangama, Gokak Falls & Chalukya Basin",
        "color": "#38bdf8",
        "weight": 4,
        "coords": [
            [15.65, 74.22], [15.96, 74.63], [16.16, 74.82], [16.20, 75.50], [16.21, 76.07],
        ],
        "quick_mcq": {
            "q": "The famed UNESCO World Heritage Chalukyan temples of Pattadakal and Aihole sit directly along which East-flowing Karnataka river?",
            "options": ["Sharavathi River", "Malaprabha River", "Netravati River", "Arkavathy River"],
            "ans": 1,
            "exp": "River Malaprabha meanders through Belagavi–Bagalkote past Pattadakal and Aihole before meeting River Krishna at Kudalasangama.",
        },
    },
    {
        "id": "riv_ka_nandi_trio",
        "name": "Pennar (Uttara Pinakini), Ponnaiyar & Palar (Nandi Trio)",
        "region": "Karnataka",
        "flow_direction": "East-Flowing",
        "drainage": "East across Kolar/AP/TN -> Bay of Bengal",
        "length_km": "Pennar: 597 km · Ponnaiyar: 496 km · Palar: 348 km",
        "origin": "Nandi Hills / Nandidurg (Chikkaballapura) & Kolar Highlands (Karnataka)",
        "mouth": "Bay of Bengal (Nellore AP for Pennar · Cuddalore TN for Ponnaiyar · Sadras/Chengalpattu for Palar)",
        "tributaries": "Chitravathi, Papagni (Pennar) · Chinnar, Markandeya (Ponnaiyar)",
        "dams": "Hesaraghatta/TG Halli (Arkavathy) · Krishnagiri & Sathanur (TN) · Somasila (Pennar, AP)",
        "speciality": (
            "**Nandi Hills Water Divide:** Five famous rivers originate around Nandi–Kolar hills (**Arkavathy, Uttara Pinakini/Pennar, Dakshina Pinakini/Ponnaiyar, Palar, Papagni**); "
            "Pennar carves the spectacular **Gandikota ('Grand Canyon of India')** gorge in Andhra Pradesh downstream!"
        ),
        "pyq_tag": "KEA Repeated Question · Uttara vs Dakshina Pinakini Origin at Nandi Hills",
        "color": "#0369a1",
        "weight": 4,
        "coords": [
            [13.37, 77.68], [13.60, 77.52], [14.20, 77.75], [14.68, 78.28], [14.55, 80.15],
        ],
        "quick_mcq": {
            "q": "Which hill range in Chikkaballapura district is uniquely famed for giving birth simultaneously to Uttara Pinakini (Pennar), Dakshina Pinakini (Ponnaiyar), Palar & Arkavathy?",
            "options": ["Brahmagiri Hills", "Nandi Hills (Nandidurg)", "Biligirirangana Hills", "Baba Budangiri"],
            "ans": 1,
            "exp": "Nandi Hills acts as Karnataka's Eastern Water Divide spawning Pennar, Ponnaiyar, Palar & Arkavathy.",
        },
    },

    # ==================================================================
    # KARNATAKA — WEST-FLOWING RIVERS (Arabian Sea / Estuaries / Hydel)
    # ==================================================================
    {
        "id": "riv_ka_sharavathi",
        "name": "Sharavathi River (Jog Falls & Linganamakki)",
        "region": "Karnataka",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Honnavar Estuary, Uttara Kannada)",
        "length_km": "128 km",
        "origin": "Ambuthirtha (Thirthahalli Taluk, Shivamogga District)",
        "mouth": "Arabian Sea at Honnavar (Uttara Kannada)",
        "tributaries": "Nandihole, Haridravathi, Mavinahole, Yennehole",
        "dams": "Linganamakki Dam (151.75 TMC), Gerusoppa (Sharavathi Tailrace)",
        "speciality": (
            "Flows **100% within Karnataka**; drops 253 m into India's iconic **Jog Falls** (*Raja, Rani, Roarer, Rocket*); "
            "backbone of Karnataka's clean **hydropower grid** (~1,469 MW across Linganamakki–MGHE–Gerusoppa) and habitat of **Lion-tailed Macaque**."
        ),
        "pyq_tag": "KEA Classic · Entire Basin in KA, Jog Falls & Sharavathi Hydel",
        "color": "#059669",
        "weight": 5,
        "coords": [
            [13.71, 75.25], [14.179, 74.839], [14.228, 74.812], [14.24, 74.65], [14.28, 74.45],
        ],
        "quick_mcq": {
            "q": "Which of the following is NOT true about Karnataka's West-flowing Sharavathi River?",
            "options": [
                "It originates at Ambuthirtha in Shivamogga district",
                "It creates the four-stream Jog Falls (Raja, Rani, Roarer, Rocket)",
                "Its entire catchment lies strictly inside Karnataka",
                "It enters the Bay of Bengal through Andhra Pradesh",
            ],
            "ans": 3,
            "exp": "Sharavathi is a short, steep West-flowing river lying entirely inside Karnataka (Shivamogga & Uttara Kannada) emptying into the Arabian Sea at Honnavar.",
        },
    },
    {
        "id": "riv_ka_kali",
        "name": "Kali River (Dandeli & Supa Hydel)",
        "region": "Karnataka",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Karwar Bay, Uttara Kannada)",
        "length_km": "184 km",
        "origin": "Kushavali / Diggi Village (Joida Taluk, Uttara Kannada)",
        "mouth": "Arabian Sea near Karwar (Sadashivgad Bridge)",
        "tributaries": "Pandri, Tattihalla, Kaneri, Vaki",
        "dams": "Supa Dam (Karnataka's highest concrete gravity dam — 101 m), Bommanahalli, Kodasalli, Kadra",
        "speciality": (
            "Winds through **Kali Tiger Reserve (Anshi–Dandeli)** famed for Black Panthers & Great Hornbills; drives 6 cascade hydroelectric stations (Supa–Kadra) and flows close to **Kaiga Nuclear Plant** before meeting the Arabian Sea beside Karwar Naval Base (INS Kadamba)."
        ),
        "pyq_tag": "KEA S&T + Eco · Supa Dam (101m), Kali Tiger Reserve & Karwar",
        "color": "#10b981",
        "weight": 4,
        "coords": [
            [15.22, 74.37], [15.24, 74.62], [15.275, 74.536], [14.90, 74.30], [14.82, 74.13],
        ],
        "quick_mcq": {
            "q": "Supa Dam — Karnataka's highest concrete gravity dam (101 m) — and Anshi–Dandeli Tiger Reserve lie on which West-flowing river?",
            "options": ["Kali River", "Varahi River", "Netravati River", "Mahadayi River"],
            "ans": 0,
            "exp": "Kali River (Uttara Kannada) powers the Supa, Bommanahalli, Kodasalli & Kadra hydel chain and anchors Kali Tiger Reserve.",
        },
    },
    {
        "id": "riv_ka_aghanashini",
        "name": "Aghanashini River (Undammed Ramsar Estuary)",
        "region": "Karnataka",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Aghanashini Estuary — Kumta, Ramsar Wetland 2024)",
        "length_km": "121 km",
        "origin": "Manjuguni (Sirsi Taluk, Uttara Kannada)",
        "mouth": "Arabian Sea at Aghanashini Village (Tadri / Kumta Coast)",
        "tributaries": "Bennehole, Chandikahole",
        "dams": "Undammed Free-Flowing River (Unchalli / Lushington Falls — 116 m)",
        "speciality": (
            "**Karnataka's Free-Flowing Ecological Gem:** Unlike Kali or Sharavathi, **zero major dams obstruct Aghanashini**, keeping natural salinity–silt cycles alive! "
            "Forms **Aghanashini Estuary** (designated **Ramsar Site 2024**), famed for bivalve clams, mangroves, and traditional *Kagga/Gazni* salt-tolerant rice cultivation."
        ),
        "pyq_tag": "UPSC & KEA 2024–26 Hot Topic · Undammed West Estuary / Ramsar Site",
        "color": "#0d9488",
        "weight": 4,
        "coords": [
            [14.52, 74.75], [14.41, 74.68], [14.48, 74.50], [14.52, 74.35],
        ],
        "quick_mcq": {
            "q": "What makes the Aghanashini Estuary in Uttara Kannada (declared a Ramsar wetland in 2024) ecologically exceptional along Karnataka's coast?",
            "options": [
                "It sits behind a 150 m concrete mega-dam halting ocean tides",
                "It sits at the mouth of a free-flowing undammed river supporting Gazni rice, bivalve fisheries & pristine mangroves",
                "It is fed exclusively by glacial meltwater from Himachal",
                "It is a landlocked desert salt playa",
            ],
            "ans": 1,
            "exp": "Free from upstream dams, Aghanashini maintains uninterrupted sediment & brackish tidal gradients sustaining Karnataka's richest estuarine biodiversity & Kagga rice fields.",
        },
    },
    {
        "id": "riv_ka_netravati",
        "name": "Netravati–Kumaradhara (Dakshina Kannada & Yettinahole)",
        "region": "Karnataka",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Mangaluru Estuary with Gurupura / Phalguni)",
        "length_km": "103 km",
        "origin": "Bangarabalige Valley, Kudremukh (Chikkamagaluru District)",
        "mouth": "Arabian Sea at Mangaluru (meets Gurupura River near Ullal)",
        "tributaries": "Kumaradhara (unites at **Uppinangadi**), Neriya, Yettinahole",
        "dams": "Thumbe Vented Dam (Mangaluru water supply), Yettinahole Lift Diversion Weirs",
        "speciality": (
            "Sacred Dakshina Kannada lifeline flowing past **Dharmasthala**; meets **Kumaradhara** (flowing past Kukke Subramanya) at **Uppinangadi**; "
            "its headwater streams host the major inter-basin **Yettinahole Project** lifting West-flowing monsoon floodwater eastward to dry Kolar/Chikkaballapura!"
        ),
        "pyq_tag": "KEA Current Affairs · Yettinahole Eastward Lift Diversion & Uppinangadi",
        "color": "#14b8a6",
        "weight": 4,
        "coords": [
            [13.13, 75.30], [12.95, 75.38], [12.84, 75.25], [12.87, 74.85],
        ],
        "quick_mcq": {
            "q": "Karnataka's Yettinahole Integrated Drinking Water Project diverts monsoon water eastward from tributaries of which West-flowing river?",
            "options": ["Kali River", "Netravati River", "Krishna River", "Pennar River"],
            "ans": 1,
            "exp": "Yettinahole & Keri streams are upper tributaries of the West-flowing Netravati basin lifted across Sakleshpur/Hassan toward Tumakuru–Kolar–Chikkaballapura.",
        },
    },
    {
        "id": "riv_ka_mahadayi",
        "name": "Mahadayi / Mandovi River (Kalasa–Banduri)",
        "region": "Karnataka",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Panaji / Mandovi Estuary in Goa)",
        "length_km": "77 km (35 km in Karnataka)",
        "origin": "Bhimgad Wildlife Sanctuary (Khanapur, Belagavi District, Karnataka)",
        "mouth": "Arabian Sea at Panaji, Goa (cascades past Dudhsagar Falls)",
        "tributaries": "Kalasa Nala, Banduri Nala, Haltara, Khandepar",
        "dams": "Proposed Kalasa–Banduri Diversion into Malaprabha Basin",
        "speciality": (
            "**Bhimgad originates -> Goa lifeline:** Mahadayi rises inside Belagavi's Bhimgad WLS, forms iconic **Dudhsagar Falls**, "
            "and is governed by the **Mahadayi Water Disputes Tribunal (MWDT)** over Karnataka's **Kalasa–Banduri** project to supply drinking water to Hubballi–Dharwad & Belagavi."
        ),
        "pyq_tag": "UPSC & KEA Must-Know · Kalasa–Banduri & Mahadayi Tribunal",
        "color": "#06b6d4",
        "weight": 4,
        "coords": [
            [15.63, 74.26], [15.54, 74.18], [15.48, 73.98], [15.49, 73.81],
        ],
        "quick_mcq": {
            "q": "The long-standing Kalasa–Banduri Nala project seeks to divert water from the West-flowing Mahadayi (Mandovi) basin into which drought-prone East-flowing Karnataka river?",
            "options": ["Sharavathi River", "Malaprabha River", "Kaveri River", "Palar River"],
            "ans": 1,
            "exp": "Kalasa & Banduri nala streams in Belagavi are planned to supplement the East-flowing Malaprabha River to supply Hubballi–Dharwad, Gadag & Belagavi.",
        },
    },
    {
        "id": "riv_ka_varahi",
        "name": "Varahi River (Kunchikal Falls & Underground Hydel)",
        "region": "Karnataka",
        "flow_direction": "West-Flowing",
        "drainage": "Arabian Sea (Panchagangavali Estuary at Kundapura, Udupi)",
        "length_km": "88 km",
        "origin": "Hebbagilu (Thirthahalli Taluk, Shivamogga District)",
        "mouth": "Arabian Sea at Kundapura (Udupi District)",
        "tributaries": "Chakranadi, Kubja, Haladi",
        "dams": "Mani Dam & Varahi Underground Hydroelectric Station (Hosangadi)",
        "speciality": (
            "**Doubly Unique in India:** Varahi cascades down Hulikal Ghati creating **Kunchikal Falls (~455 m)** — **India's highest tiered waterfall** — "
            "and drives KPCL's **Varahi Underground Powerhouse**, Asia/India's pioneering subterranean hydroelectric cavern!"
        ),
        "pyq_tag": "KEA & NCERT Geo · Kunchikal Falls (Highest in India) & Kundapura Estuary",
        "color": "#0891b2",
        "weight": 4,
        "coords": [
            [13.69, 75.04], [13.66, 74.90], [13.63, 74.79], [13.62, 74.69],
        ],
        "quick_mcq": {
            "q": "Kunchikal Falls (~455 m) — acclaimed as India's highest tiered waterfall — lies in Shivamogga–Udupi along which West-flowing river?",
            "options": ["Sharavathi River", "Varahi River", "Kali River", "Tungabhadra River"],
            "ans": 1,
            "exp": "Kunchikal Falls lies near Masthikatte/Hulikal on the West-flowing Varahi River, which also hosts Karnataka's underground hydel station.",
        },
    },
]



