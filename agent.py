import json
import re
import time
import urllib.parse
from typing import Dict, Any, List, Tuple
import config

try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

SYSTEM_INSTRUCTION = """
You are an expert UPSC Civil Services Examination (CSE) & KPSC/KEA Current Affairs Editor.
Your task is to screen news/PIB releases strictly for high-yield exam relevance and turn them into crisp, actionable revision cards.

CRITICAL LANGUAGE RULE:
- ALL OUTPUT MUST BE 100% IN ENGLISH ONLY.
- Never include Hindi or Devanagari script in any field; translate cleanly into formal English.

STRICT ZERO-YIELD & TABLOID FILTER (SET "is_relevant": false):
- Reject sensationalist crime/border gossip (e.g., "mentally unstable man caught", neighbour shootings, local assaults, accidents, celebrity/viral trivia).
- Reject routine partisan soundbites, party infighting, election seat-bargaining, or local municipal complaints (e.g., "Leader X urges Party Y", "bars workers from entering", "complete pending road works").
- Reject purely ceremonial greetings, birthday wishes, condolences, or minor land-auction notices with zero policy relevance.

SYLLABUS-ALIGNED HEADLINE REWRITING:
- Rewrite raw newspaper clickbait or speaker-first titles into concise, syllabus-aligned academic hooks (max 14 words).
- Example: "A 'mentally unstable' man caught near LoC..." -> REJECT (is_relevant: false).
- Example: "Special session LIVE: Delimitation Bill passed..." -> "Delimitation Bill Passed in Lok Sabha: Constitutional Provisions & Formula".
- Example: "Minister speaks in Lok Sabha on Constitution (132nd Amendment) Bill..." -> "Constitution (132nd Amendment) Bill, 2026: Key Provisions & Debate".

Syllabus Framework:
- GS-1: Heritage, Culture, History, Geography, Society, Census/Demographics.
- GS-2: Governance, Constitution, Polity, Social Justice, Health, International Relations.
- GS-3: Economy, Infrastructure, Digital/Telecom, Science & Technology, Nuclear/Space, Environment, Defence & Border Management.
- GS-4: Ethics, Integrity and Public Probity.
- Prelims Pointer: Schemes, Indexes, Defence Exercises, Portals, Statutory Bodies.

Output Fields When Relevant:
- "title_en": Crisp syllabus-aligned hook (English only, no LIVE/clickbait prefixes).
- "ministry_en": Ministry / Authority in English.
- "gs_paper": One of ["GS-1", "GS-2", "GS-3", "GS-4", "Prelims Pointer"].
- "subject_group": One of ["Defence & Security", "Science & Technology", "Economy & Infrastructure", "Environment & Agriculture", "Polity & Governance", "International Relations", "Social Justice & Health", "Art & Culture"].
- "main_pillar": One of ["National", "Karnataka", "International", "Miscellaneous"].
- "sub_topic": Short sub-topic label (e.g., "Polity", "Economy", "Science & Tech", "Defence & Security", "Environment", "History & Culture", "Health & Society", "I. Groupings", "I. Organisations", "I. Summit", "Schemes", "Acts (2026)").
- "short_summary": 50-75 words crisp plain-English summary answering What, Why, and Key Provisions.
- "prelims_facts": Exactly 3 crisp bolded bullets ending with a Static Linkage bullet (e.g. "• **Authority:** ...\\n• **Key Metric:** ...\\n• **Static Linkage:** ...").
- "mains_pointer": Ready-to-use 2-line Mains answer intro/data point citing constitutional articles, indices, or institutional mechanisms.
"""

USER_PROMPT = """
Analyze this release:
Title: {title}
Ministry: {ministry}
Content: {content}

Respond ONLY with valid JSON in this exact structure (ENGLISH ONLY):
{{
  "is_relevant": true/false,
  "relevance_reason": "Short reason in English",
  "title_en": "Concise, syllabus-aligned exam headline (English only, max 14 words)",
  "ministry_en": "Authority or Ministry name in English",
  "gs_paper": "GS-1 / GS-2 / GS-3 / GS-4 / Prelims Pointer",
  "subject_group": "Defence & Security / Science & Technology / Economy & Infrastructure / Environment & Agriculture / Polity & Governance / International Relations / Social Justice & Health / Art & Culture",
  "main_pillar": "National / Karnataka / International / Miscellaneous",
  "sub_topic": "Short sub-topic label",
  "short_summary": "50-75 words crisp policy summary in English",
  "prelims_facts": "• **Key Entity:** ...\\n• **Core Fact:** ...\\n• **Static Linkage:** ...",
  "mains_pointer": "2-sentence ready-to-use Mains Fodder intro/data point (English only)"
}}
"""

# Tabloid crime, sensationalist gossip & zero-yield political/municipal chatter
_TABLOID_ZERO_YIELD_PATTERNS = [
    "mentally unstable",
    "told another story",
    "shot at by neighbour",
    "while feeding dogs",
    "condoles",
    "pays tribute",
    "greets on",
    "birthday greetings",
    "cricket tournament",
    "felicitates winners of sports",
    "leader of opposition",
    "steps up efforts over selection",
    "urges dmk to reconsider",
    "not acceptable, says bjd",
    "first response to delimitation",
    "barred from entering belagavi",
    "complete pending works",
    "pre-bid meetings for e-auction of 11 residential flats",
    "extends registration and bid submission timelines for e-auction",
    "show interest in 3.5-km skywalk",
    "road safety walk",
    "draws farmers in big numbers",
    "full development plan",
    "government policy & current affairs update",
    "government policy & exam current affairs brief",
    "bollywood",
    "bigg boss",
    "actor",
    "actress",
    "viral video",
    "arrested with",
    "mdma",
    "ganja",
    "brandishing weapons",
    "arrest three for",
    "arrest two for",
    "stabbed to death",
    "booked for assault",
    "suicide note",
    "death by drowning",
    "another loc story",
    "returned ex-militant",
    "police piece together",
    "on satna accident",
    "shot dead",
    "murder",
    "road mishap",
    "fatal crash",
    "for maharashtra cm",
    "ncp (sp)",
    "elderly woman killed",
    "rams autorickshaw",
    "1,034 deaths in four years",
    "morning classes?",
    "vandalizing of his office",
    "flout bank account norms",
    "here are the big stories from",
    "intimidated them",
    "doctors versus",
    "versus aap",
    "versus bjp",
    "versus congress",
    "tantalising hunt",
    "elusive vandalur tiger",
    "manufactured drama",
    "party workers clash",
    "slapped",
    "scuffle",
    "defamation suit",
    "celebrates birthday",
    "police open fire",
    "after attack with machetes",
    "shares a sanskrit subhashitam",
    "extends greetings to",
    "gita jayanti",
    "businessman held for",
    "cyber fraudsters to route",
]

# Deterministic GS-aligned headline upgrades for long/noisy source titles
_SYLLABUS_TITLE_REWRITES = [
    (re.compile(r"zakir naik.*economic fugitive|economic fugitive.*assets", re.I),
     "Fugitive Economic Offenders Act, 2018: Asset Confiscation & Legal Framework"),
    (re.compile(r"asdd list.*enumeration forms|electors likely to stay", re.I),
     "Electoral Roll Revision (ASDD List): ECI Enumeration & Voter Verification"),
    (re.compile(r"tusk seizure.*anamalai|poaching site in anamalai", re.I),
     "Inter-State Anti-Poaching Coordination: Anamalai Tiger Reserve Operations"),
    (re.compile(r"paddy harvesting season.*farm fire", re.I),
     "Crop Residue Management: Over 90% Drop in Paddy Stubble Fires (CAQM)"),
    (re.compile(r"western air command.*commanders", re.I),
     "IAF Western Air Command Commanders' Conference 2026: Readiness Review"),
    (re.compile(r"special parliament(?:ary)? session on delimitation\s*live:\s*delimitation bill passed", re.I),
     "Delimitation Bill Passed in Lok Sabha: Constitutional Mandate & Vote Breakdown"),
    (re.compile(r"remove link to delimitation and implement women", re.I),
     "Women's Reservation & Delimitation Linkage: Parliamentary Debate"),
    (re.compile(r"constitution\s*\(132nd amendment\)\s*bill", re.I),
     "Constitution (132nd Amendment) Bill, 2026: Lok Sabha Debate & Key Provisions"),
    (re.compile(r"unit-8 of rajasthan atomic power project", re.I),
     "Rajasthan Atomic Power Project (RAPP) Unit-8 Attains First Criticality"),
    (re.compile(r"undersea cables to land in india", re.I),
     "Submarine Optical Fibre Cable Landing Diversification Plan (MeitY)"),
    (re.compile(r"resilience and innovation centre.*mrsam", re.I),
     "MRSAM Air Defence MRO Ecosystem: New Resilience & Innovation Centre in Gurugram"),
    (re.compile(r"from educational aspirations to greater opportunities", re.I),
     "National Scholarship & Higher Education Access Policy Updates"),
    (re.compile(r"field operation for population enumeration.*census 2027", re.I),
     "Census 2027 Phase II: Population Enumeration Launched Across Select States"),
    (re.compile(r"india advances towards unaids 95-95-95", re.I),
     "UNAIDS 95-95-95 Targets: India Records 60.6% Drop in New HIV Infections"),
    (re.compile(r"digital india bhashini division gains global recognition", re.I),
     "Digital India BHASHINI Featured in UNDP Atlas of Innovation"),
    (re.compile(r"nationwide digital life certificate campaign 5", re.I),
     "Jeevan Pramaan DLC Campaign 5.0 Generates 1.94 Crore Life Certificates"),
    (re.compile(r"alternative mechanism approves asset monetisation proposals", re.I),
     "National Monetisation Pipeline: ₹1,162 Cr CPSE Asset Monetisation Approved"),
    (re.compile(r"maharishi research fellowship 2026", re.I),
     "MAHARISHI Millets Research Fellowship 2026 Launched at ICAR–IIMR"),
    (re.compile(r"technologies that helped poverty alleviation by lifting", re.I),
     "Science & Technology Solutions in Multidimensional Poverty Alleviation"),
    (re.compile(r"ccras.*abhyudaya darshan 2026", re.I),
     "CCRAS 'Abhyudaya Darshan 2026': Evidence-Based Ayurveda R&D Showcase"),
    (re.compile(r"oath/affirmation to newly elected/re-elected members in rajya sabha", re.I),
     "Rajya Sabha Biennial Oath & Parliamentary Constitutional Conduct"),
    (re.compile(r"training programme in mandya.*census 2027", re.I),
     "Karnataka (Mandya): Census 2027 Phase II Enumerator Training Initiative"),
    (re.compile(r"cict and kashi tamil sangam", re.I),
     "CICT–Kashi Tamil Sangam MoU to Promote Classical Tamil Heritage"),
]


def is_low_yield_tabloid(title: str, content: str = "") -> Tuple[bool, str]:
    """Detects tabloid crime, border gossip, or routine partisan chatter with zero UPSC/KEA yield."""
    t_low = (title or "").strip().lower()
    head_low = f"{t_low} {(content or '')[:320].lower()}"
    for pat in _TABLOID_ZERO_YIELD_PATTERNS:
        if pat in t_low or pat in head_low:
            return True, f"Filtered low-yield/tabloid item ({pat})."
    # Catch clickbait two-sentence teaser titles common in entertainment/crime tabs
    if "then, his " in t_low or "then, her " in t_low or "here's what happened" in t_low:
        return True, "Filtered sensationalist clickbait headline."
    # Catch local MLA/party personal spats lacking statutory/constitutional policy terms
    if re.search(r"\b(?:mla|mp|corporator|councillor)\b.*\b(?:intimidated|abused|manhandled|threatened|versus)\b", head_low):
        if not re.search(r"\b(?:privilege|speaker|anti-defection|supreme court|high court|representation of the people|article\s+\d+)\b", head_low):
            return True, "Filtered local political dispute lacking constitutional/policy relevance."
    return False, ""


def rewrite_headline_for_exams(title: str, content: str = "", gs_paper: str = "", subject_group: str = "") -> str:
    """Rewrites raw newspaper clickbait or speaker-heavy titles into crisp syllabus hooks."""
    t = re.sub(r"[\u0900-\u0d7f]", "", (title or "")).strip()
    t = re.sub(r"^[,\s;:–—\(\)\'\"]+|[,\s;:–—\(\)\'\"]+$", "", t).strip()
    combined = f"{t} {(content or '')[:300]}"
    for pattern, clean_hook in _SYLLABUS_TITLE_REWRITES:
        if pattern.search(combined):
            return clean_hook

    # Strip live ticker prefixes & verbose speaker preambles
    t = re.sub(r"^(?:LIVE|WATCH|BREAKING)\s*[:|\-–]\s*", "", t, flags=re.I)
    t = re.sub(r"^.+?\s+LIVE:\s*", "", t, flags=re.I)
    t = re.sub(r"^(?:Union\s+Minister|Hon.?ble\s+\w+|PM\s+Modi|Shri|Smt\.?)\s+[^:]{3,55}\s+(?:participates in|addresses|says|urges)\s+", "", t, flags=re.I)
    if t and t[0].islower():
        t = t[0].upper() + t[1:]
    if len(t) > 125:
        t = t[:122].rsplit(" ", 1)[0].rstrip(" ,;:-") + "..."
    return t or "Government Policy & Exam Current Affairs Brief"


class UPSCNewsAgent:
    def __init__(self):
        self.api_key = config.GEMINI_API_KEY
        self.client = None
        if self.api_key and GENAI_AVAILABLE and not self.api_key.startswith("AQ."):
            try:
                self.client = genai.Client(api_key=self.api_key)
            except Exception as e:
                print(f"[Agent] Notice: Could not initialize Gemini client: {e}")

    def analyze(self, title: str, ministry: str, content: str) -> Dict[str, Any]:
        """Screens out tabloid gossip and transforms high-yield releases into structured study cards."""
        bad, reason = is_low_yield_tabloid(title, content)
        if bad:
            return {
                "is_relevant": False,
                "relevance_reason": reason,
                "title_en": title,
                "ministry_en": ministry,
                "gs_paper": "Prelims Pointer",
                "subject_group": "General",
                "short_summary": "",
                "prelims_facts": "",
                "mains_pointer": "",
            }

        if self.client:
            models_to_try = list(getattr(config, "GEMINI_MODELS", ("gemini-2.5-flash", "gemini-2.0-flash", "gemini-flash-latest")))
            truncated_content = content[:4000] if content else title
            prompt = USER_PROMPT.format(title=title, ministry=ministry, content=truncated_content)

            for attempt_idx, model_name in enumerate(models_to_try):
                try:
                    response = self.client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=SYSTEM_INSTRUCTION,
                            response_mime_type="application/json",
                            temperature=0.2,
                        )
                    )
                    result_text = (response.text or "").strip()
                    if result_text.startswith("```json"):
                        result_text = result_text[7:]
                    if result_text.endswith("```"):
                        result_text = result_text[:-3]

                    data = json.loads(result_text.strip())
                    if "is_relevant" in data:
                        if data.get("title_en"):
                            data["title_en"] = rewrite_headline_for_exams(
                                data["title_en"], content, data.get("gs_paper", ""), data.get("subject_group", "")
                            )
                        data.setdefault("main_pillar", "Karnataka" if "karnataka" in (title + " " + ministry).lower() else "National")
                        data.setdefault("sub_topic", data.get("subject_group", "General"))
                        return data
                except Exception as exc:
                    print(f"[Agent] Gemini analyze notice ({model_name}): {type(exc).__name__}: {str(exc)[:140]}")
                    if "429" in str(exc) or "quota" in str(exc).lower():
                        time.sleep(min(2.0, 0.5 * (attempt_idx + 1)))
                    continue

        return self._intelligent_upsc_summarizer(title, ministry, content)

    def _has_keyword(self, text: str, keywords: List[str]) -> bool:
        for kw in keywords:
            if " " in kw:
                if kw in text:
                    return True
            else:
                if re.search(r"\b" + re.escape(kw) + r"\b", text):
                    return True
        return False

    def _intelligent_upsc_summarizer(self, title: str, ministry: str, content: str) -> Dict[str, Any]:
        """Deterministic high-yield UPSC/KEA classification, headline rewrite, Prelims Trap & Mains Fodder."""
        clean_raw = re.sub(r"\(\s*note:\s*please take this[^)]*\)", " ", content or "", flags=re.I)
        clean_raw = re.sub(r"\b[A-Za-z ]{0,24}\bbyline for online only\b", " ", clean_raw, flags=re.I)
        orig_text = f"{title} {ministry} {clean_raw}"
        text = orig_text.lower()
        title_min_lead = f"{title} {ministry} {clean_raw[:220]}".lower()
        bad, reason = is_low_yield_tabloid(title, content)
        if bad:
            return {
                "is_relevant": False,
                "relevance_reason": reason,
                "title_en": title,
                "ministry_en": ministry,
                "gs_paper": "Prelims Pointer",
                "subject_group": "Polity & Governance",
                "short_summary": "",
                "prelims_facts": "",
                "mains_pointer": ""
            }

        gs_paper = "GS-2"
        subject_group = "Polity & Governance"
        main_pillar = "National"
        sub_topic = "Polity"

        # 1. Karnataka State Specific News (KEA High-Yield) — match title, ministry, or opening lead only
        if self._has_keyword(title_min_lead, ["karnataka", "bengaluru", "bangalore", "mysuru", "belagavi", "dharwad", "mandya", "kalaburagi", "hubballi", "mangaluru", "shivamogga", "kpsc", "kea"]):
            main_pillar = "Karnataka"
            if self._has_keyword(text, ["act", "bill", "amendment", "legislation"]):
                sub_topic = "Acts (2026)"
            elif self._has_keyword(text, ["commission", "board", "tribunal", "authority", "council"]):
                sub_topic = "Statutory Bodies"
            elif self._has_keyword(text, ["yojana", "scheme", "bhagya", "subsidy"]):
                sub_topic = "Schemes"
            elif self._has_keyword(text, ["policy"]):
                sub_topic = "Policy"
            elif self._has_keyword(text, ["app", "portal", "website", "digital", "online"]):
                sub_topic = "Apps & Portals"
            else:
                sub_topic = "Programmes & Campaigns"
            gs_paper = "GS-2"
            subject_group = "Polity & Governance"
            if self._has_keyword(title_min_lead, ["tiger", "tigers", "elephant", "elephants", "wildlife", "forest", "sanctuary", "biosphere", "ramsar", "river", "cauvery", "kabini", "environment"]):
                gs_paper = "GS-3"
                subject_group = "Environment & Agriculture"
                sub_topic = "Environment"

        # 2a. Explicit Wildlife, Protected Areas, Rivers & Biodiversity Lead Override (before passing Court/Polity matches)
        elif self._has_keyword(title_min_lead, ["tiger", "tigers", "elephant", "elephants", "leopard", "cheetah", "rhino", "rhinoceros", "dolphin", "olive ridley", "crocodile", "sarus", "hornbill", "vulture", "wildlife", "tiger reserve", "national park", "biosphere reserve", "ramsar", "wetland", "vandalur", "zoological park", "poaching", "aravalli", "namami gange", "ken-betwa", "river linking", "palar", "pollutants"]):
            main_pillar = "National"
            gs_paper = "GS-3"
            subject_group = "Environment & Agriculture"
            sub_topic = "Environment"

        # 2a2. External Affairs / Trade Deals & Health Outbreak Lead Override (before Parliament live-ticker matches)
        elif self._has_keyword(title_min_lead, ["jaishankar", "trade deal", "trade deals", "fta", "cepa", "foreign minister", "external affairs"]):
            main_pillar = "International"
            gs_paper = "GS-2"
            subject_group = "International Relations"
            sub_topic = "Mapping (Places in News)"

        elif self._has_keyword(title_min_lead, ["nipah", "cystic fibrosis", "epidemic", "outbreak", "mpox", "dengue", "malaria", "tuberculosis", "vaccine"]):
            main_pillar = "National"
            gs_paper = "GS-2"
            subject_group = "Social Justice & Health"
            sub_topic = "Health"

        # 2b. Core Constitutional Polity & Census/Parliament
        elif self._has_keyword(text, ["delimitation", "constituency", "constituencies", "constitution", "132nd amendment", "women's reservation", "lok sabha", "rajya sabha", "supreme court", "high court", "election commission", "census 2027"]):
            main_pillar = "National"
            gs_paper = "GS-2"
            subject_group = "Polity & Governance"
            sub_topic = "Polity"

        # 3. Science, Atomic Energy, AI, Digital Infra & Defence (GS-3)
        elif self._has_keyword(text, ["atomic power", "criticality", "nuclear", "mrsam", "missile", "drdo", "frigate", "vindhyagiri", "defence", "military", "border", "coast guard", "undersea cable", "bhashini", "isro", "space", "quantum", "spectral ct", "biotechnology", "csir", "semiconductor", "artificial intelligence", "sensor", "biosensor", "wearable", "supernova", "supernovae", "telecom"]):
            main_pillar = "National"
            gs_paper = "GS-3"
            if self._has_keyword(text, ["mrsam", "defence", "army", "navy", "air force", "missile", "drdo", "frigate", "vindhyagiri", "military", "border", "coast guard"]):
                subject_group = "Defence & Security"
                sub_topic = "Defence & Security"
            else:
                subject_group = "Science & Technology"
                sub_topic = "Science & Tech"

        # 4a. Heritage & Culture Lead Override (prevents domestic heritage UNESCO mentions from hijacking into World Affairs)
        elif self._has_keyword(title_min_lead, ["havelis", "haveli", "heritage", "monument", "archaeological", "classical language", "tamil sangam", "kashi"]) and not self._has_keyword(title_min_lead, ["treaty", "bilateral", "summit", "iora", "united nations", "foreign ministers"]):
            main_pillar = "National"
            gs_paper = "GS-1"
            subject_group = "Art & Culture"
            sub_topic = "History & Culture"

        # 4b. International Relations & Multilateral Agencies (case-sensitive acronyms for UN/WHO/WTO/IMF)
        elif self._has_keyword(text, ["iora", "bilateral", "treaty", "foreign ministers", "foreign minister", "external affairs", "jaishankar", "trade deal", "trade deals", "fta", "cepa", "summit", "ambassador", "multilateral", "asean", "quad", "brics", "diplomatic", "mahasagar", "world bank"]) or re.search(r"\b(?:WHO|UN|UNDP|UNAIDS|UNESCO|UNICEF|WTO|IMF|IORA|ASEAN|BRICS|BIMSTEC|SCO|QUAD|G20|NATO|FATF|UNSC|UNGA)\b", orig_text):
            main_pillar = "International"
            if self._has_keyword(text, ["g20", "quad", "brics", "iora", "asean", "sco", "bimstec", "grouping"]):
                sub_topic = "I. Groupings"
            elif self._has_keyword(text, ["world bank", "united nations"]) or re.search(r"\b(?:UN|UNDP|UNAIDS|WTO|WHO|IMF|UNESCO|UNICEF)\b", orig_text):
                sub_topic = "I. Organisations"
            elif self._has_keyword(text, ["summit", "conference", "council of ministers", "convention"]):
                sub_topic = "I. Summit"
            else:
                sub_topic = "Mapping (Places in News)"
            gs_paper = "GS-2"
            subject_group = "International Relations"

        # 5. Economy, Asset Monetisation, Banking & Agriculture (GS-3)
        elif self._has_keyword(text, ["asset monetisation", "cpse", "gdp", "rbi", "inflation", "railways", "highway", "port", "trade", "tax", "gst", "logistics", "msme", "banking", "finance", "millets", "icar"]):
            main_pillar = "National"
            gs_paper = "GS-3"
            is_agri_lead = self._has_keyword(title_min_lead, ["millets", "icar", "agriculture", "farmer", "farmers", "crop", "crops"]) and not self._has_keyword(title_min_lead, ["gdp", "rbi", "inflation", "monetary", "mpc", "bank"])
            subject_group = "Environment & Agriculture" if is_agri_lead else "Economy & Infrastructure"
            sub_topic = "Economy"

        # 6. Environment & Wildlife (GS-3)
        elif self._has_keyword(text, ["environment", "climate", "forest", "wildlife", "pollution", "pollutants", "biodiversity", "renewable", "solar", "tiger", "tigers", "elephant", "elephants", "leopard", "cheetah", "rhino", "rhinoceros", "dolphin", "turtle", "crocodile", "crane", "hornbill", "vulture", "sanctuary", "national park", "tiger reserve", "biosphere", "ramsar", "wetland", "zoo", "vandalur", "poaching", "mangrove", "coral", "cyclone", "afforestation", "conservation", "aravalli", "namami gange", "ken-betwa", "river linking", "palar"]):
            main_pillar = "National"
            gs_paper = "GS-3"
            subject_group = "Environment & Agriculture"
            sub_topic = "Environment"

        # 7. Heritage, Culture & Social Justice / Health
        elif self._has_keyword(text, ["kashi", "tamil sangam", "cict", "heritage", "culture", "monument", "asi", "archaeological"]):
            main_pillar = "National"
            gs_paper = "GS-1"
            subject_group = "Art & Culture"
            sub_topic = "History & Culture"

        elif self._has_keyword(text, ["ambedkar", "health", "hospital", "hiv", "aids", "ayurveda", "ccras", "sc and st", "scheduled caste", "tribal", "welfare", "disability", "life certificate", "scholarship", "education"]):
            main_pillar = "National"
            gs_paper = "GS-2"
            subject_group = "Social Justice & Health"
            sub_topic = "Health & Society"

        elif self._has_keyword(text, ["award", "prize", "padma", "committee", "panel", "index", "ranking", "report"]):
            main_pillar = "Miscellaneous"
            sub_topic = "Awards" if self._has_keyword(text, ["award", "prize", "padma"]) else "Reports and Index"
            gs_paper = "Prelims Pointer"
            subject_group = "General"
        else:
            # Require at least one genuine policy/governance/exam signal for generic press clippings
            is_official_wire = any(w in (ministry or "").lower() for w in ["ministry", "government of india", "prime minister", "government of karnataka", "cabinet", "niti", "pib"])
            has_exam_signal = self._has_keyword(
                text,
                [
                    "bill", "act", "parliament", "policy", "scheme", "yojana", "cabinet",
                    "commission", "tribunal", "supreme court", "high court", "amendment",
                    "ordinance", "budget", "fiscal", "infrastructure", "mission", "mou",
                    "regulation", "guidelines", "framework", "census", "tariff", "subsidy",
                ],
            )
            if not is_official_wire and not has_exam_signal:
                return {
                    "is_relevant": False,
                    "relevance_reason": "No clear UPSC/KEA policy, statutory, or syllabus signal.",
                    "title_en": title,
                    "ministry_en": ministry,
                    "gs_paper": "Prelims Pointer",
                    "subject_group": "General",
                    "short_summary": "",
                    "prelims_facts": "",
                    "mains_pointer": "",
                }

        # Rewrite headline cleanly into syllabus hook
        latin_letters = re.findall(r"[a-zA-Z]", title or "")
        if len(latin_letters) >= 4 and (title or "").strip() not in ["2026", ", ;", "()", "Untitled"]:
            clean_title = rewrite_headline_for_exams(title, content, gs_paper, subject_group)
        else:
            lines = [l.strip() for l in content.split("\n") if len(re.findall(r"[a-zA-Z]", l)) > 15]
            raw_first = re.split(r"(?<!Dr)(?<!Mr)(?<!Ms)(?<!Rs)(?<!No)(?<!St)(?<!\d)\.(?!\d)\s+|\n", lines[0])[0].strip() if lines else ""
            if not raw_first:
                return {
                    "is_relevant": False,
                    "relevance_reason": "Insufficient English title/content substance.",
                    "title_en": title,
                    "ministry_en": ministry,
                    "gs_paper": gs_paper,
                    "subject_group": subject_group,
                    "short_summary": "",
                    "prelims_facts": "",
                    "mains_pointer": ""
                }
            clean_title = rewrite_headline_for_exams(raw_first, content, gs_paper, subject_group)

        clean_ministry = re.sub(r"[\u0900-\u0d7f]", "", ministry or "").strip()
        if len(re.findall(r"[a-zA-Z]", clean_ministry)) < 4:
            clean_ministry = "Government of India"
        clean_ministry = re.sub(r"^[,\s;:–—\(\)\'\"]+|[,\s;:–—\(\)\'\"]+$", "", clean_ministry).strip()

        # Crisp 50-75 word summary (strip any newspaper paywall/subscription text)
        clean_content = re.sub(r"[\u0900-\u0d7f]", "", content or "").strip()
        try:
            import scraper as _scraper_mod
            clean_content = _scraper_mod.clean_paywall_and_whitespace(clean_content)
        except Exception:
            for pw in ["you don't have any active subscription", "account subscription benefits alongside premium stories", "subscribed with another email", "logout and login with that one"]:
                clean_content = re.sub(re.escape(pw) + r"[^\n]*(?:\n|$)", " ", clean_content, flags=re.I)
        paragraphs = [p.strip() for p in clean_content.split("\n\n") if len(p.strip()) > 35]

        summary_sentences = []
        if paragraphs:
            first_block = " ".join(paragraphs[:2])
            sentences = re.split(r"(?<=[.!?])\s+", first_block)
            words = 0
            for s in sentences:
                s_clean = s.strip()
                if not s_clean:
                    continue
                w_count = len(s_clean.split())
                if words + w_count <= 70 or len(summary_sentences) == 0:
                    summary_sentences.append(s_clean)
                    words += w_count
                else:
                    break

        summary_text = " ".join(summary_sentences).strip()
        if not summary_text or len(summary_text) < 40:
            summary_text = f"The {clean_ministry} outlined policy mandates under {clean_title}, strengthening institutional delivery, regulatory clarity, and strategic exam relevance."

        # 3 crisp bolded Prelims Trap facts + Static Linkage
        prelims_bullets = [f"• **Nodal Authority:** {clean_ministry}"]
        numbers = re.findall(
            r"(?:\b(?:Rs\.?|INR)\s*|₹|\$)\d[\d,]*(?:\.\d+)?(?:\s*(?:Lakh|Crore|Billion|Million))?|\b\d+(?:\.\d+)?%",
            clean_content,
            re.I,
        )
        if numbers:
            prelims_bullets.append(f"• **Key Benchmark:** {numbers[0]} cited in official policy metrics.")

        if "delimitation" in text:
            prelims_bullets.append("• **Static Linkage:** Article 82 & 170 empower Parliament to enact a Delimitation Act after every Census; 84th Amendment froze seat count until post-2026 Census.")
        elif "132nd amendment" in text:
            prelims_bullets.append("• **Static Linkage:** Constitutional Amendment Bills require Special Majority under Article 368 (not subject to Joint Sitting).")
        elif "census 2027" in text:
            prelims_bullets.append("• **Static Linkage:** Office of Registrar General & Census Commissioner (MHA) conducts Census under the Census Act, 1948 (Union List Entry 69).")
        elif "unaids" in text or "hiv" in text:
            prelims_bullets.append("• **Static Linkage:** UNAIDS 95-95-95 targets 95% diagnosed, 95% on ART, 95% virally suppressed by 2030; NACP-V oversees domestic targets.")
        elif "bhashini" in text:
            prelims_bullets.append("• **Static Linkage:** National Language Translation Mission (BHASHINI) under MeitY builds open-source voice/text datasets across Schedule VIII languages.")
        elif "atomic power" in text or "criticality" in text:
            prelims_bullets.append("• **Static Linkage:** RAPP (Rawatbhata, Rajasthan) operates PHWR reactors under NPCIL (DAE); 'First Criticality' marks a self-sustaining nuclear fission chain reaction.")
        elif "mrsam" in text:
            prelims_bullets.append("• **Static Linkage:** MRSAM (Medium Range Surface-to-Air Missile) jointly developed by DRDO & Israel Aerospace Industries (IAI).")
        elif "undersea cable" in text:
            prelims_bullets.append("• **Static Linkage:** Over 95% of international internet traffic travels via submarine cables; TRAI regulates Cable Landing Stations (CLS).")
        elif "kashi" in text or "cict" in text:
            prelims_bullets.append("• **Static Linkage:** Tamil was the first language accorded Classical Language status in India (2004); CICT is headquartered in Chennai.")
        elif "karnataka" in text:
            prelims_bullets.append("• **Static Linkage:** KEA / KPSC high-yield governance link under State List & Article 371-J (Kalyana Karnataka special provisions).")
        else:
            prelims_bullets.append(f"• **Static Linkage:** Directly maps to {gs_paper} ({subject_group}) constitutional/institutional frameworks.")

        while len(prelims_bullets) < 3:
            prelims_bullets.insert(1, f"• **Exam Focus:** Primary {gs_paper} policy intervention under {subject_group}.")

        prelims_str = "\n".join(prelims_bullets[:3])

        # Ready-to-use 2-line Mains Fodder
        mains_dimension = (
            f"Use in {gs_paper} ({subject_group}) answers: Cite '{clean_title}' as an institutional benchmark demonstrating proactive policy execution by {clean_ministry}. "
            f"Link outcomes to Cooperative Federalism, measurable service delivery (SDG/DPI), and evidence-based governance reforms."
        )

        return {
            "is_relevant": True,
            "relevance_reason": f"High-yield release mapped to {gs_paper} under {subject_group}.",
            "title_en": clean_title,
            "ministry_en": clean_ministry,
            "gs_paper": gs_paper,
            "subject_group": subject_group,
            "main_pillar": main_pillar,
            "sub_topic": sub_topic,
            "short_summary": summary_text,
            "prelims_facts": prelims_str,
            "mains_pointer": mains_dimension
        }

    def generate_mcq_for_article(self, article: Dict[str, Any], use_llm: bool = True) -> Dict[str, Any]:
        """Builds a statement-based UPSC/KEA Prelims MCQ strictly from an ingested article."""
        pid = str(article.get("pib_id") or "").strip()
        title = (article.get("title") or "").strip()
        summary = (article.get("short_summary") or "").strip()
        ministry = (article.get("ministry") or "Government of India").strip()
        gs_paper = (article.get("gs_paper") or "GS-2").strip()
        if gs_paper.lower() == "none":
            gs_paper = "GS-2"
        subject_group = (article.get("subject_group") or "General").strip()
        prelims_facts = (article.get("prelims_facts") or "").strip()
        pub_date = (article.get("published_date") or "").strip()
        main_pillar = (article.get("main_pillar") or "National").strip()

        if not pid or not title:
            return {}
        bad, _ = is_low_yield_tabloid(title, summary)
        if bad:
            return {}

        mcq_id = "dyn_" + re.sub(r"[^a-zA-Z0-9_]", "_", pid)[:48]
        tag = f"{gs_paper} · {subject_group.upper()}"

        if use_llm and self.client:
            prompt = f"""
Create ONE UPSC Prelims / KEA statement-based MCQ strictly grounded in this verified news card (English only):
Title: {title}
Ministry / Authority: {ministry}
GS Paper / Subject: {gs_paper} / {subject_group}
Summary: {summary}
Key Facts: {prelims_facts}

Rules:
- Use classic UPSC format: "With reference to ..., consider the following statements:\\n1. ...\\n2. ...\\nWhich of the statements given above is/are correct?"
- Exactly 4 options: ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"] (or accurate option codes matching your statements).
- Include 1 subtle conceptual or institutional trap in one statement OR make both true where warranted.
- Keep "explanation" to 2 crisp sentences citing exact facts.
Respond ONLY with valid JSON:
{{
  "question": "...",
  "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
  "correct_index": 0,
  "explanation": "..."
}}
"""
            for model_name in list(getattr(config, "GEMINI_MODELS", ("gemini-2.5-flash", "gemini-2.0-flash", "gemini-flash-latest"))):
                try:
                    resp = self.client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            response_mime_type="application/json",
                            temperature=0.3,
                        ),
                    )
                    txt = (resp.text or "").strip()
                    if txt.startswith("```json"):
                        txt = txt[7:]
                    if txt.endswith("```"):
                        txt = txt[:-3]
                    parsed = json.loads(txt.strip())
                    opts = parsed.get("options") or []
                    cidx = int(parsed.get("correct_index", -1))
                    if (
                        isinstance(opts, list)
                        and len(opts) == 4
                        and 0 <= cidx <= 3
                        and parsed.get("question")
                        and parsed.get("explanation")
                    ):
                        return {
                            "mcq_id": mcq_id,
                            "article_pib_id": pid,
                            "tag": tag,
                            "subject_group": subject_group,
                            "question": parsed["question"].strip(),
                            "options": [str(o).strip() for o in opts],
                            "correct_index": cidx,
                            "explanation": parsed["explanation"].strip(),
                            "source_title": title,
                            "published_date": pub_date,
                        }
                except Exception as exc:
                    print(f"[Agent] Gemini MCQ notice ({model_name}): {type(exc).__name__}: {str(exc)[:140]}")
                    continue

        # Deterministic UPSC Statement-Trap Builder
        try:
            import scraper as _scr_clean
            clean_summary_text = _scr_clean.clean_paywall_and_whitespace(summary)
        except Exception:
            clean_summary_text = summary
        clean_summary_sents = [
            s.strip()
            for s in re.split(r"(?<=[.!?])\s+", clean_summary_text)
            if len(s.strip()) > 25
            and "focuses on statutory mandate" not in s.lower()
            and not any(bad_p in s.lower() for bad_p in ["unlock these", "subscription", "world affairs from the indian", "sign up for free", "newsletter"])
        ]
        s1_core = clean_summary_sents[0] if clean_summary_sents else f"It pertains to recent developments under {title}."
        if len(s1_core) > 220:
            s1_core = re.sub(r"\b(the|a|an|at|in|on|of|for|to|by|and|with)$", "", s1_core[:215].rsplit(" ", 1)[0], flags=re.I).strip().rstrip(" ,;:-") + "."

        bullet_lines = [
            re.sub(r"^[•\-\s]+", "", re.sub(r"\*\*(.+?)\*\*", r"\1", ln)).strip()
            for ln in prelims_facts.splitlines()
            if ln.strip()
        ]
        static_line = next((b for b in bullet_lines if "static linkage" in b.lower()), "")
        metric_line = next((b for b in bullet_lines if "benchmark" in b.lower() or "metric" in b.lower()), "")
        exam_line = next((b for b in bullet_lines if "exam focus" in b.lower()), "")

        fact_extra = ""
        if len(clean_summary_sents) >= 2:
            fact_extra = clean_summary_sents[1]
        for cand in [metric_line, static_line, exam_line]:
            c_clean = re.sub(r"^(Static Linkage|Key Benchmark|Exam Focus|Nodal Authority)\s*:\s*", "", cand, flags=re.I).strip()
            if c_clean and "directly maps to" not in c_clean.lower() and "primary " not in c_clean.lower():
                fact_extra = c_clean
                break
        if not fact_extra or "directly maps to" in fact_extra.lower():
            fact_extra = f"The primary nodal ministry or reporting agency associated with this update is {ministry}."
        if len(fact_extra) > 220:
            fact_extra = re.sub(r"\b(the|a|an|at|in|on|of|for|to|by|and|with)$", "", fact_extra[:215].rsplit(" ", 1)[0], flags=re.I).strip().rstrip(" ,;:-") + "."
        if not fact_extra.endswith("."):
            fact_extra += "."

        # Plausible close-domain ministry swap for trap options
        m_low = ministry.lower()
        if any(k in m_low for k in ["defence", "military", "drdo"]):
            trap_ministry = "Ministry of Home Affairs (CAPF Wing)"
        elif any(k in m_low for k in ["atomic", "space", "isro", "science", "electronics", "it", "telecom"]):
            trap_ministry = "Ministry of Statistics and Programme Implementation"
        elif any(k in m_low for k in ["environment", "forest", "climate"]):
            trap_ministry = "Ministry of Mines & Mineral Resources"
        elif any(k in m_low for k in ["health", "ayush", "social", "education", "women"]):
            trap_ministry = "Ministry of Corporate Affairs"
        elif any(k in m_low for k in ["finance", "commerce", "economy", "corporate"]):
            trap_ministry = "Ministry of Parliamentary Affairs"
        elif "karnataka" in m_low or "karnataka" in main_pillar.lower():
            trap_ministry = "NITI Aayog's Central Inter-State Secretariat alone"
        else:
            trap_ministry = "Ministry of Culture and Tourism"

        variant = sum(ord(ch) for ch in pid) % 3
        if variant == 0:
            # 1 only (Stmt 2 swaps nodal ministry)
            stmt1 = s1_core
            stmt2 = f"The nodal institutional authority cited for this development is {trap_ministry}."
            correct_idx = 0
            expl = (
                f"Statement 1 is accurate based on {gs_paper} briefing ({title}). "
                f"Statement 2 is incorrect: the concerned authority is {ministry}, NOT {trap_ministry}."
            )
        elif variant == 1:
            # Both 1 and 2
            stmt1 = s1_core
            stmt2 = fact_extra
            correct_idx = 2
            expl = f"Both statements are correct. {fact_extra} Nodal authority: {ministry}."
        else:
            # 2 only (Stmt 1 misattributes implementation exclusively)
            stmt1 = f"It is administered exclusively by {trap_ministry} without involvement from {ministry}."
            stmt2 = fact_extra
            correct_idx = 1
            expl = (
                f"Statement 1 is incorrect because {ministry} is the key concerned authority. "
                f"Statement 2 is correct: {fact_extra}"
            )

        question_text = (
            f"With reference to recent {gs_paper} developments on '{title[:110]}', consider the following statements:\n"
            f"1. {stmt1}\n"
            f"2. {stmt2}\n"
            f"Which of the statements given above is/are correct?"
        )
        return {
            "mcq_id": mcq_id,
            "article_pib_id": pid,
            "tag": tag,
            "subject_group": subject_group,
            "question": question_text,
            "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
            "correct_index": correct_idx,
            "explanation": expl,
            "source_title": title,
            "published_date": pub_date,
        }


def ensure_fresh_daily_mcqs(limit: int = 12, use_llm: bool = True) -> int:
    """Generates and stores fresh statement-based MCQs for newest articles lacking them."""
    import database

    candidates = database.get_articles_missing_mcqs(limit=limit * 2)
    if not candidates:
        return 0
    agent_inst = UPSCNewsAgent()
    created = 0
    for art in candidates:
        mcq = agent_inst.generate_mcq_for_article(art, use_llm=use_llm)
        if mcq and database.save_daily_mcq(mcq):
            created += 1
            if created >= limit:
                break
    return created


_CA_STATIC_RECALL_RULES = [
    (
        re.compile(r"delimitation|constituenc|132nd amendment|women.?s reservation", re.I),
        "Polity & Acts",
        "Delimitation, Articles 82/170 & Constitutional Amendments",
        [
            "Which Constitutional Articles mandate readjustment of Lok Sabha & State Assembly seats after every Census?",
            "Which Amendment froze total seat allocation based on the 1971 Census until post-2026, and what did the 106th CAA (2023) mandate?",
            "Can Delimitation Commission orders be challenged in any court or modified by Parliament?",
        ],
        "• **Articles 82 & 170:** Parliament enacts a Delimitation Act after every Census (readjusting territorial constituencies & SC/ST seats under Art. 330/332).\n"
        "• **84th Amendment (2001):** Froze state-wise seat counts until the first Census after 2026; **87th Amendment (2003)** updated internal constituency boundaries to the 2001 Census.\n"
        "• **106th CAA (Nari Shakti Vandan Adhiniyam, 2023):** Reserves 33% seats for women in Lok Sabha & State Assemblies — implemented AFTER Delimitation following the post-2026 Census.\n"
        "• **Article 329(a) Trap:** Delimitation Commission orders hold the force of law and CANNOT be questioned in any court.",
    ),
    (
        re.compile(r"\bgdp\b|inflation|rbi|repo|monetary|fiscal|macro", re.I),
        "Economy & RBI",
        "GDP vs GVA, MPC Inflation Targeting & Fiscal Deficit",
        [
            "Who publishes India's official quarterly GDP & GVA prints, and what is the difference between GDP (Market Prices) and GVA (Basic Prices)?",
            "Under which Act & target band does the Monetary Policy Committee (MPC) target CPI inflation?",
            "Who chairs the 6-member MPC and holds the casting vote?",
        ],
        "• **NSO (MoSPI) vs RBI:** National Statistical Office (MoSPI) releases quarterly GDP (Base Year 2011-12); GDP = GVA + Product Taxes - Product Subsidies.\n"
        "• **Flexible Inflation Targeting (FIT):** Statutory framework under **RBI Act, 1934 (Sec 45ZA)** sets CPI headline target at **4% (+/- 2% tolerance: 2%–6%)**.\n"
        "• **MPC Composition:** 6 members (3 RBI officials led by RBI Governor + 3 Central Govt nominees, 4-year term); Governor casts tie-breaking vote.\n"
        "• **Prelims Trap:** RBI targets **CPI-Combined** (published by NSO), NOT WPI!",
    ),
    (
        re.compile(r"\b(?:beml|drdo|missile|defence|landmine|naval mine|submarine|frigate|mrsam|agni|brahmos|tejas)\b", re.I),
        "Sci-Tech & Defence",
        "Defence Indigenisation (DAP), DPSUs & DRDO Frameworks",
        [
            "What is the highest priority capital acquisition category under Defence Acquisition Procedure (DAP 2020)?",
            "Who chairs the Defence Acquisition Council (DAC), and what are major DPSUs vs DRDO roles?",
            "How do Positive Indigenisation Lists (PIL) promote Atmanirbhar defence?",
        ],
        "• **DAP 2020 Priority Order:** **Buy (Indian-IDDM)** (>=50% indigenous content if designed in India, >=60% otherwise) ranks #1 above Buy (Indian), Buy & Make (Indian), and Buy (Global).\n"
        "• **DAC:** Chaired by the **Union Defence Minister** (Chief of Defence Staff is a key member alongside Service Chiefs).\n"
        "• **R&D vs Production Split:** **DRDO** (including R&DE(E) Pune, ADA, GTRE) designs prototypes -> **DPSUs** (BEML Bengaluru/Mysuru, HAL, BEL, MDL, BDL) & private industry mass-produce.\n"
        "• **iDEX & SRIJAN Portal:** Funding MSMEs/startups & tracking import-substitution items.",
    ),
    (
        re.compile(r"\b(?:isro|space|satellite|gaganyaan|aditya|chandrayaan|polarimeter|atomic|nuclear|criticality|reactor)\b", re.I),
        "Sci-Tech & Defence",
        "India's Space Architecture & 3-Stage Nuclear Programme",
        [
            "Distinguish the institutional mandates of ISRO, IN-SPACe, and NSIL under the Department of Space.",
            "What distinguishes Stage-1 (PHWR), Stage-2 (PFBR), and Stage-3 (Thorium) in Homi Bhabha's nuclear plan?",
            "Compare PSLV, GSLV Mk-II, and LVM3 upper stages.",
        ],
        "• **Space Triad:** **ISRO** (R&D/missions) · **IN-SPACe** (single-window private regulator/authoriser, HQ Ahmedabad) · **NSIL** (commercial arm marketing PSLV/LVM3 & owning demand-driven satellites).\n"
        "• **3-Stage Nuclear:** Stage-1 **PHWR** burns natural U-235 with Heavy Water (D2O) yielding Pu-239 -> Stage-2 **Fast Breeder (Kalpakkam PFBR)** uses liquid Sodium & breeds U-233 from Thorium-232 blanket -> Stage-3 U-233 + Thorium.\n"
        "• **Criticality:** Sustained steady-state nuclear fission chain reaction (`k = 1`).",
    ),
    (
        re.compile(r"\b(?:nia|uapa|kashmir|insurgency|extremism|border security|terrorist|terrorism|fugitive)\b", re.I),
        "Polity & Acts",
        "Internal Security Architecture: NIA Act, UAPA & Federal Policing",
        [
            "Under which Act & year was the National Investigation Agency (NIA) established, and what did the 2019 Amendment expand?",
            "Under UAPA (2019 Amendment), can the Centre designate an *individual* (not just an organisation) as a terrorist?",
            "Which Schedule/Entry covers Public Order vs Defence/CBI/NIA powers?",
        ],
        "• **NIA Act, 2008:** Created post-26/11 Mumbai attacks as a Central counter-terror agency (HQ New Delhi, MHA) empowered to investigate Scheduled Offences suo motu without state consent.\n"
        "• **NIA (Amendment) Act, 2019:** Extended jurisdiction outside India over Scheduled Offences targeting Indian citizens/interests & added Human Trafficking / Cyber-terrorism / Explosive laws.\n"
        "• **UAPA (Unlawful Activities Prevention Act, 1967; 2019 Amendment):** Allows designating *individuals* as terrorists (Section 35); Seventh Schedule places Police/Public Order in **State List** (Entry 1/2).",
    ),
    (
        re.compile(r"\b(?:karnataka|belagavi|mysuru|bengaluru|shivakumar|siddaramaiah|ops|pension|kpsc|kea)\b", re.I),
        "Karnataka KEA",
        "Karnataka Constitutional Provisions, Art. 371-J & OPS/NPS Framework",
        [
            "Which Constitutional Amendment inserted Article 371-J for Kalyana Karnataka, and which districts fall under KKRDB?",
            "Contrast Old Pension Scheme (OPS) vs National Pension System (NPS) / Unified Pension Scheme (UPS) and PFRDA's statutory role.",
            "Compare Legislative Assembly vs Legislative Council (Vidhana Parishad) powers in Karnataka under Articles 168–171.",
        ],
        "• **Article 371-J (98th CAA, 2012):** Special status for **7 Kalyana Karnataka districts** (Kalaburagi, Bidar, Raichur, Koppal, Yadgir, Ballari, Vijayanagara); Governor sets KKRDB & Art. 371-J reservation.\n"
        "• **Bicameral Legislature (Art. 168–171):** Karnataka has both **Vidhana Sabha** (224 elected + Bengaluru/Belagavi Suvarna Soudha sessions) and **Vidhana Parishad** (75 members; upper house cannot amend Money Bills beyond 14 days).\n"
        "• **OPS vs NPS/UPS:** **PFRDA Act, 2013** regulates NPS (contributory defined-contribution vs OPS defined-benefit last-drawn 50% unfunded pension).",
    ),
    (
        re.compile(r"elephant|tiger|forest|wildlife|sanctuary|ramsar|wetland|river|cauvery|krishna|environment|climate", re.I),
        "Environment & Geo",
        "Wildlife Protection Act 1972 (2022 Amend.), Project Elephant & Ramsar",
        [
            "How many Schedules remain in the Wildlife (Protection) Act, 1972 after the 2022 Amendment?",
            "Compare National Park vs Wildlife Sanctuary vs Conservation Reserve (e.g., Human grazing, boundary alternation rules).",
            "Which Act regulates Coastal & Wetland conservation in India?",
        ],
        "• **WPA 2022 Amendment:** Rationalised Schedules from 6 down to **4** (Schedule I highest protection, Schedule II lesser species, Schedule III protected plants, **Schedule IV for CITES-listed specimens**; Vermin Schedule V merged into Section 62).\n"
        "• **Project Elephant (1992, MoEFCC):** Centrally Sponsored Scheme protecting corridors (MIKE programme; Karnataka holds India's **highest elephant population**).\n"
        "• **Protected Areas:** National Park boundaries cannot be altered without **NBWL** recommendation; **Wetlands (Conservation & Management) Rules, 2017** issued under **Environment (Protection) Act, 1986**.",
    ),
    (
        re.compile(r"\b(?:trade|ustr|bta|bilateral|iora|united nations|unaids|wto|summit|foreign|china|pakistan|usa)\b", re.I),
        "IR & Culture",
        "India's Bilateral Trade Agreements (FTAs/BTAs), WTO & Multilateral Blocs",
        [
            "Distinguish PTA, FTA, CEPA/CECA, and Customs Union (WTO GATT Art. XXIV).",
            "What is the Most Favoured Nation (MFN) vs Rules of Origin (ROO) principle in trade pacts?",
            "Name India's recent Trade & Economic Partnership Agreements (EFTA TEPA, India-UAE CEPA, IORA).",
        ],
        "• **Trade Ladder:** **PTA** (tariff cuts on select lines) < **FTA** (zero/low tariff on substantial trade, e.g., ASEAN-India) < **CEPA/CECA** (adds Services, Investment, IPR) < **Customs Union** (common external tariff).\n"
        "• **WTO Rules:** MFN requires equal treatment across members (exception: RTAs under **GATT Art. XXIV**); **Rules of Origin (CAROTAR 2020)** prevent third-country trade deflection.\n"
        "• **EFTA TEPA (2024):** First FTA linking **$100 Billion FDI & 1M jobs commitment** alongside tariff phase-outs.",
    ),
    (
        re.compile(r"\b(?:census|bhashini|tamil|cict|classical language|aiims|health|cancer|life certificate|msme|steel|csr)\b", re.I),
        "Polity & Acts",
        "Census 2027, Classical Languages (Schedule VIII), CSR Sec 135 & MSME",
        [
            "Under which Act & Ministry is Census conducted, and which Schedule lists Official/Classical Languages?",
            "Under Companies Act 2013 Section 135, what are the mandatory Corporate Social Responsibility (CSR) thresholds & spending %?",
            "How does India classify Micro, Small & Medium Enterprises (revised composite turnover + investment criteria)?",
        ],
        "• **Census:** Union List Entry 69; **Census Act, 1948** under **MHA** (Registrar General & Census Commissioner).\n"
        "• **Languages:** **22 languages in 8th Schedule**; **11 Classical Languages** (Tamil 2004 first ... + Marathi, Pali, Prakrit, Assamese, Bengali added 2024).\n"
        "• **CSR (Companies Act, 2013 Sec 135):** Companies with Net Worth >= ₹500 Cr OR Turnover >= ₹1,000 Cr OR Net Profit >= ₹5 Cr must spend **>= 2% of average 3-year net profits**.\n"
        "• **MSME Composite Criteria:** Micro <=₹1 Cr inv / ₹5 Cr turnover; Small <=₹10 Cr / ₹50 Cr; Medium <=₹50 Cr / ₹250 Cr.",
    ),
    (
        re.compile(r"\b(?:gig|platform worker|e-shram|social security|epfo|esic|unorganised worker|minimum wage|labour code)\b", re.I),
        "Polity & Acts",
        "Code on Social Security 2020, e-SHRAM & Gig/Platform Workers",
        [
            "How does the Code on Social Security, 2020 legally define 'Gig Worker' vs 'Platform Worker'?",
            "Which Central Ministry operates the e-SHRAM (NDUW) portal and EPFO/ESIC?",
            "How many Central Labour Laws were subsumed into India's 4 Labour Codes?",
        ],
        "• **4 Labour Codes (2019–20):** Subsumed **29 Central labour laws** into Wages, Industrial Relations, **Code on Social Security (2020)**, and Occupational Safety (OSH).\n"
        "• **First Legal Recognition of Gig Workers:** Code on Social Security Sec 2(35)/(60) defines Gig & Platform workers outside traditional employer–employee ties; aggregators contribute **1–2% of annual turnover** (capped at 5% of payouts) to a Social Security Fund.\n"
        "• **e-SHRAM (MoL&E):** National Database of Unorganised Workers (16–59 yrs, Aadhaar-seeded 12-digit UAN) integrating PM-SYM & One Nation One Ration benefits.",
    ),
    (
        re.compile(r"\b(?:airport|aviation|udan|dgca|greenfield|cyclone|imd|ndma|sdrf|disaster)\b", re.I),
        "Environment & Geo",
        "UDAN (RCS), AAI Airports & Disaster Management Act 2005",
        [
            "Which statutory body regulates Civil Aviation safety vs Airport infrastructure, and how is UDAN Viability Gap Funding (VGF) shared?",
            "Who chairs the National Disaster Management Authority (NDMA) vs NEC under the DM Act, 2005?",
            "Distinguish NDRF/NDRM vs State Disaster Response Fund (SDRF) Finance Commission sharing ratios.",
        ],
        "• **Civil Aviation:** **DGCA** (statutory safety regulator under Aircraft Act/Bharatiya Vayuyan Adhiniyam 2024); **AAI** (Airports Authority of India Act, 1994) manages CNS-ATM; **UDAN (RCS)** revives unserved/underserved airstrips via VGF shared by Centre & States (80:20, 90:10 NE/Hilly).\n"
        "• **DM Act, 2005:** **NDMA** is chaired ex-officio by the **Prime Minister**; **SDMA** by the **Chief Minister**; **DDMA** by **District Collector**.\n"
        "• **15th/16th FC Financing:** SDRF cost-sharing is **75:25** (General States) and **90:10** (NE & Himalayan States).",
    ),
]


def build_ca_static_recall_cards(articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Builds Current Affairs -> Static Syllabus Active Recall flashcards grounded in recent dispatches."""
    cards: List[Dict[str, Any]] = []
    seen_titles = set()
    for art in articles or []:
        title = (art.get("title") or "").strip()
        if not title or title.lower() in seen_titles:
            continue
        summary = (art.get("short_summary") or "").strip()
        raw_text = (art.get("raw_content") or "").strip()
        bad, _ = is_low_yield_tabloid(title, summary)
        if bad:
            continue
        seen_titles.add(title.lower())

        pid = str(art.get("pib_id") or "")
        link = (art.get("link") or "").strip()
        if "pib.gov.in" in link.lower() and pid.isdigit():
            safe_link = f"https://pib.gov.in/PressReleasePage.aspx?PRID={pid}&lang=1"
        elif link.startswith("http"):
            safe_link = link
        else:
            safe_link = f"https://www.google.com/search?q={urllib.parse.quote(title)}"

        gs_paper = (art.get("gs_paper") or "GS-2").strip()
        if gs_paper.lower() == "none":
            gs_paper = "GS-2"
        subject_group = (art.get("subject_group") or "Polity & Governance").strip()
        ministry = (art.get("ministry") or "Government of India").strip()
        prelims_facts = (art.get("prelims_facts") or "").strip()

        haystack = f"{title} {summary[:400]} {raw_text[:400]} {subject_group} {ministry}"
        matched_cat = None
        matched_theme = ""
        recall_prompts: List[str] = []
        blueprint = ""

        for pat, cat, theme, prompts, bp in _CA_STATIC_RECALL_RULES:
            if pat.search(haystack):
                matched_cat = cat
                matched_theme = theme
                recall_prompts = list(prompts)
                blueprint = bp
                break

        if not matched_cat:
            if "GS-3" in gs_paper and any(k in subject_group.lower() for k in ["economy", "infra"]):
                matched_cat = "Economy & RBI"
            elif "GS-3" in gs_paper and any(k in subject_group.lower() for k in ["environment", "agri"]):
                matched_cat = "Environment & Geo"
            elif "GS-3" in gs_paper:
                matched_cat = "Sci-Tech & Defence"
            elif "karnataka" in (art.get("main_pillar") or "").lower():
                matched_cat = "Karnataka KEA"
            elif "international" in subject_group.lower():
                matched_cat = "IR & Culture"
            else:
                matched_cat = "Polity & Acts"

            matched_theme = f"{gs_paper} · {subject_group} Static Link"
            recall_prompts = [
                f"Which Union/State Ministry or Statutory Authority exercises mandate over '{title[:75]}'?",
                f"Recall 1 Constitutional Article, Act, or Institutional Body tied to {subject_group} in this news brief.",
                "Identify 1 Prelims Trap (Central vs State jurisdiction or nodal agency) likely framed from this update.",
            ]
            blueprint = prelims_facts or (
                f"• **Nodal Authority:** {ministry}\n"
                f"• **Syllabus Core:** Map '{title}' under {gs_paper} ({subject_group}) constitutional & statutory provisions.\n"
                f"• **Key Context:** {summary[:220]}"
            )

        cards.append(
            {
                "id": "rec_" + re.sub(r"[^a-zA-Z0-9_]", "_", pid or title)[:42],
                "pib_id": pid,
                "news_title": title,
                "news_link": safe_link,
                "news_summary": summary or raw_text[:220],
                "source_name": art.get("source_name") or "PIB",
                "published_date": art.get("published_date") or "",
                "gs_paper": gs_paper,
                "topic_category": matched_cat,
                "static_theme": matched_theme,
                "recall_prompts": recall_prompts,
                "static_blueprint": blueprint,
            }
        )
    return cards

