import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import agent
import config
import database
import interactive_map
import main
import media_verifier
import scraper
import sync_github
import telegram_notifier
import thematic_assets
import wildlife_habitat


class TempDBTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp_dir = tempfile.TemporaryDirectory()
        self._orig_db_path = config.DB_PATH
        self._orig_init = database._DB_INITIALIZED
        config.DB_PATH = Path(self._tmp_dir.name) / "test_pib.db"
        database._DB_INITIALIZED = False
        database.init_db(force=True)

    def tearDown(self):
        database._DB_INITIALIZED = self._orig_init
        config.DB_PATH = self._orig_db_path
        self._tmp_dir.cleanup()


class TestScraperAndTextCleaning(unittest.TestCase):
    def test_deterministic_id_invariant(self):
        self.assertEqual(
            scraper.deterministic_id("PIB", "https://pib.gov.in/PressReleasePage.aspx?PRID=2342826&lang=1"),
            "2342826",
        )
        id1 = scraper.deterministic_id("NEWS", "https://example.com/a?utm_source=x")
        id2 = scraper.deterministic_id("NEWS", "https://example.com/a/")
        self.assertEqual(id1, id2)

    def test_camelcase_preserved_and_tag_concat_fixed(self):
        cleaned = scraper.clean_paywall_and_whitespace(
            "Explore MyGov and YouTube or eGramSwaraj portals. HealthAyush announced a mission."
        )
        self.assertIn("MyGov", cleaned)
        self.assertIn("YouTube", cleaned)
        self.assertIn("eGramSwaraj", cleaned)
        self.assertIn("Health. Ayush", cleaned)

    def test_nhrc_stuck_tokens_and_paywall_scrubbed(self):
        cleaned = scraper.clean_paywall_and_whitespace(
            "NHRC takessuo motucognizance of hostel collapse. Additional Subscription Benefits Need help with your subscription?"
        )
        self.assertIn("takes suo", cleaned.lower())
        self.assertIn("motu cognizance", cleaned.lower())
        self.assertNotIn("additional subscription benefits", cleaned.lower())
        self.assertNotIn("need help with your subscription", cleaned.lower())

    def test_english_pib_url_normalization(self):
        u = scraper.ensure_english_pib_url("https://pib.gov.in/PressReleaseIframePage.aspx?PRID=1234&lang=2")
        self.assertEqual(u, "https://pib.gov.in/PressReleasePage.aspx?PRID=1234&lang=1")

    def test_agriculture_and_hills_fallback_not_tiger(self):
        paddy_img = media_verifier.get_verified_category_image(
            "Paddy crops wither on over 1,500 acres in Sivaganga; farmers seek relief",
            "National",
            "Environment & Agriculture",
        )
        aravalli_img = media_verifier.get_verified_category_image(
            "Not a molehill: on what constitutes the Aravalli",
            "National",
            "Environment & Agriculture",
        )
        tiger_img = media_verifier.get_verified_category_image(
            "Project Tiger reserve census expansion",
            "National",
            "Environment & Agriculture",
        )
        self.assertEqual(paddy_img, media_verifier.CATEGORY_VERIFIED_IMAGES["agriculture"])
        self.assertEqual(aravalli_img, media_verifier.CATEGORY_VERIFIED_IMAGES["hills"])
        self.assertIn("bengal_tiger", tiger_img)


class TestAgentFilteringAndRecall(unittest.TestCase):
    def test_low_yield_tabloid_rejection(self):
        bad1, _ = agent.is_low_yield_tabloid("Doctors versus AAP MLA: Jammu medics say Mehraj Malik intimidated them", "")
        bad2, _ = agent.is_low_yield_tabloid("Tantalising hunt: on the elusive Vandalur tiger", "In the infinite sea of manufactured drama...")
        good, _ = agent.is_low_yield_tabloid("Cabinet approves National Quantum Mission Phase-II", "Union Cabinet approved ₹6,000 Crore.")
        self.assertTrue(bad1)
        self.assertTrue(bad2)
        self.assertFalse(good)

    def test_fallback_requires_policy_signal(self):
        ag = agent.UPSCNewsAgent()
        res_noise = ag._intelligent_upsc_summarizer("Local fair draws big weekend crowd", "City Desk", "People enjoyed music and food stalls.")
        self.assertFalse(res_noise["is_relevant"])

        res_policy = ag._intelligent_upsc_summarizer(
            "Parliament passes Constitution Amendment Bill on Delimitation",
            "Ministry of Law and Justice",
            "Lok Sabha passed the Delimitation Bill under Article 82 and Article 170.",
        )
        self.assertTrue(res_policy["is_relevant"])
        self.assertEqual(res_policy["gs_paper"], "GS-2")

        res_ir = ag._intelligent_upsc_summarizer(
            "Jaishankar hails hat-trick of trade deals in 2026",
            "National Press (The Hindu)",
            "External Affairs Minister discussed bilateral FTA negotiations.",
        )
        self.assertEqual(res_ir["subject_group"], "International Relations")
        self.assertEqual(res_ir["main_pillar"], "International")

        res_env = ag._intelligent_upsc_summarizer(
            "Supreme Court reviews Aravalli mining ban and Namami Gange progress",
            "National Press (The Hindu)",
            "Key ecological protection measures for the Aravalli hills and river pollutants.",
        )
        self.assertEqual(res_env["subject_group"], "Environment & Agriculture")
        self.assertEqual(res_env["gs_paper"], "GS-3")

        bad_crime, _ = agent.is_low_yield_tabloid("Police open fire on two offenders after attack with machetes", "")
        bad_greet, _ = agent.is_low_yield_tabloid("PM shares a Sanskrit Subhashitam on good conduct", "")
        self.assertTrue(bad_crime)
        self.assertTrue(bad_greet)

    def test_static_recall_handles_empty_link_without_nameerror(self):
        cards = agent.build_ca_static_recall_cards(
            [
                {
                    "pib_id": "abc_1",
                    "title": "RBI Monetary Policy Committee keeps repo rate unchanged",
                    "link": "",
                    "short_summary": "MPC targeted 4% CPI inflation under the RBI Act.",
                    "gs_paper": "GS-3",
                    "subject_group": "Economy & Infrastructure",
                }
            ]
        )
        self.assertEqual(len(cards), 1)
        self.assertTrue(cards[0]["news_link"].startswith("https://www.google.com/search?q="))

    def test_deterministic_mcq_generation(self):
        ag = agent.UPSCNewsAgent()
        mcq = ag.generate_mcq_for_article(
            {
                "pib_id": "2342826",
                "title": "RAPP Unit-8 achieves First Criticality",
                "ministry": "Department of Atomic Energy",
                "gs_paper": "GS-3",
                "subject_group": "Science & Technology",
                "short_summary": "Rajasthan Atomic Power Project Unit-8 attained self-sustaining fission criticality under NPCIL.",
                "prelims_facts": "• **Nodal Authority:** DAE\n• **Key Benchmark:** 700 MWe PHWR\n• **Static Linkage:** NPCIL operates PHWRs.",
            },
            use_llm=False,
        )
        self.assertEqual(len(mcq["options"]), 4)
        self.assertIn(mcq["correct_index"], (0, 1, 2, 3))


class TestDatabaseLayer(TempDBTestCase):
    def test_wal_fts_dedup_and_profile_vault_isolation(self):
        database.save_article(
            pib_id="1001",
            title="Cabinet approves PM-PRANAM bio-fertilizer incentive scheme",
            ministry="Ministry of Chemicals and Fertilizers",
            link="https://pib.gov.in/PressReleasePage.aspx?PRID=1001&lang=1",
            raw_content="Union Cabinet approved PM-PRANAM to promote balanced fertilizer usage across States.",
            is_relevant=True,
            gs_paper="GS-3",
            subject_group="Economy & Infrastructure",
            short_summary="PM-PRANAM incentivizes states adopting alternate fertilizers.",
            published_date="09 Dec 2026 10:00AM by PIB Delhi",
        )
        self.assertTrue(database.is_article_duplicate("1001"))
        self.assertTrue(database.is_article_duplicate("other", "https://pib.gov.in/PressReleasePage.aspx?PRID=1001&lang=2"))

        hits = database.get_recent_articles(limit=10, search_query="PRANAM")
        self.assertEqual(len(hits), 1)
        light_hits = database.get_recent_articles(limit=10, search_query="PRANAM", include_raw_content=False)
        self.assertEqual(len(light_hits), 1)
        self.assertNotIn("raw_content", light_hits[0])
        self.assertIn("PM-PRANAM", database.get_article_raw_content("1001"))

        # Profile isolation
        database.toggle_vault_item("1001", profile_id="alice")
        self.assertIn("1001", database.get_vault_pib_ids("alice"))
        self.assertNotIn("1001", database.get_vault_pib_ids("bob"))


class TestTelegramAndPipeline(TempDBTestCase):
    def test_telegram_length_limit_and_escaping(self):
        notifier = telegram_notifier.TelegramNotifier()
        msg = notifier.format_message(
            {
                "title": "Test <Policy> & Reform",
                "ministry": "Ministry of Finance",
                "short_summary": "A" * 3500,
                "prelims_facts": "B" * 2000,
                "mains_pointer": "C" * 1000,
                "link": "https://pib.gov.in/PressReleasePage.aspx?PRID=99&x=1",
            }
        )
        self.assertLessEqual(len(msg), 4096)
        self.assertIn("&amp;lang=1", msg)
        self.assertIn("&lt;Policy&gt;", msg)

    def test_pipeline_runs_with_mocked_sources_without_nameerror(self):
        with (
            patch.object(scraper.PIBScraper, "fetch_latest_releases_from_rss", return_value=[
                {
                    "pib_id": "9001",
                    "title": "Cabinet approves National Green Hydrogen Mission Phase II",
                    "link": "https://pib.gov.in/PressReleasePage.aspx?PRID=9001&lang=1",
                    "published_date": "09 Dec 2026 09:00AM by PIB Delhi",
                    "content": "Union Cabinet approved ₹19,744 Crore for National Green Hydrogen Mission Phase II under MNRE.",
                    "ministry": "Ministry of New and Renewable Energy",
                    "image_url": "https://upload.wikimedia.org/wikipedia/commons/7/7e/Agni_Missile_%28DRDO%2C_Dighi%2C_Pune%2C_India_%29_%283%29.jpg",
                }
            ]),
            patch.object(scraper.PIBScraper, "fetch_pm_india_updates", return_value=[]),
            patch.object(scraper.PIBScraper, "fetch_mann_ki_baat_episodes", return_value=[]),
            patch.object(scraper.PIBScraper, "fetch_karnataka_news", return_value=[]),
            patch.object(scraper.PIBScraper, "fetch_reputed_newspapers", return_value=[]),
            patch.object(media_verifier, "check_image_health", return_value=True),
            patch.object(agent.UPSCNewsAgent, "analyze", return_value={
                "is_relevant": True,
                "title_en": "National Green Hydrogen Mission Phase II Approved",
                "ministry_en": "Ministry of New and Renewable Energy",
                "gs_paper": "GS-3",
                "subject_group": "Environment & Agriculture",
                "main_pillar": "National",
                "sub_topic": "Environment",
                "short_summary": "Union Cabinet approved Phase II of the National Green Hydrogen Mission to scale green electrolyser capacity.",
                "prelims_facts": "• **Nodal Authority:** MNRE\n• **Key Benchmark:** ₹19,744 Crore\n• **Static Linkage:** Aligns with Panchamrit 2070 Net Zero targets.",
                "mains_pointer": "Supports industrial decarbonisation and clean fuel exports under GS-3.",
            }),
        ):
            res = main.run_pipeline(force=True)
            self.assertFalse(res.get("skipped"))
            self.assertIsNone(res.get("error"))
            self.assertEqual(res.get("relevant"), 1)
            mcqs = database.get_latest_daily_mcqs(limit=5)
            self.assertGreaterEqual(len(mcqs), 1)


class TestMapAndPWA(TempDBTestCase):
    def test_map_uses_unified_atlas_and_leaflet_fallback(self):
        with patch.object(media_verifier, "fetch_wikipedia_hd_original", return_value="https://example.com/a.jpg"), \
             patch.object(config, "_get_secret", return_value=""), \
             patch.object(config, "GOOGLE_MAPS_API_KEY", ""):
            data = interactive_map.get_map_data()
            self.assertEqual(len(data["districts"]), 31)
            self.assertEqual(len(data["dams"]), 8)
            html_out = interactive_map.get_interactive_map_html(map_data_override=data)
            self.assertIn("initLeafletFallback", html_out)

    def test_pwa_manifest_and_icons_exist(self):
        base = Path(__file__).resolve().parent.parent
        manifest_path = base / "static" / "manifest.webmanifest"
        self.assertTrue(manifest_path.exists())
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["short_name"], "You to Upsc")
        for ic in manifest["icons"]:
            self.assertTrue((base / "static" / ic["src"]).exists(), f"Missing icon {ic['src']}")
        self.assertTrue((base / "static" / "icons" / "apple-touch-icon.png").exists())
        bridge = thematic_assets.get_pwa_head_bridge_html()
        self.assertIn("apple-touch-icon", bridge)
        self.assertIn("manifest.webmanifest", bridge)

    def test_sticky_nav_and_scroll_bridge(self):
        html_nav = thematic_assets.get_sticky_nav_and_scroll_bridge_html("🏛️ Polity", scroll_nonce=3)
        self.assertIn("yt-sticky-nav", html_nav)
        self.assertIn("scrollAllToTop", html_nav)
        self.assertIn("var scrollNonce = 3;", html_nav)


class TestUIUpgradesAndVaultSync(TempDBTestCase):
    def test_profile_prefs_and_quiz_attempts_persistence(self):
        database.set_profile_pref("dark_mode", "1", profile_id="tester")
        database.set_profile_pref("focus_mode", "1", profile_id="tester")
        self.assertEqual(database.get_profile_pref("dark_mode", "0", profile_id="tester"), "1")
        self.assertEqual(database.get_profile_pref("focus_mode", "0", profile_id="tester"), "1")
        self.assertEqual(database.get_profile_pref("dark_mode", "0", profile_id="other"), "0")

        database.save_quiz_attempt("mcq_alpha", "B) Option Two", True, profile_id="tester")
        database.save_quiz_attempt("mcq_beta", "A) Option One", False, profile_id="tester")
        attempts = database.get_quiz_attempts(profile_id="tester")
        self.assertEqual(attempts.get("mcq_alpha"), "B) Option Two")
        self.assertEqual(attempts.get("mcq_beta"), "A) Option One")
        self.assertEqual(database.get_quiz_attempts(profile_id="other"), {})

        database.clear_quiz_attempts(profile_id="tester")
        self.assertEqual(database.get_quiz_attempts(profile_id="tester"), {})

    def test_remove_vault_item_profile_scoped(self):
        self.assertTrue(
            database.upsert_vault_item("species_snow_leopard", {"title": "Snow Leopard"}, profile_id="alice")
        )
        self.assertTrue(
            database.upsert_vault_item("species_snow_leopard", {"title": "Snow Leopard"}, profile_id="alice")
        )
        database.toggle_vault_item("species_snow_leopard", profile_id="bob")
        self.assertIn("species_snow_leopard", database.get_vault_pib_ids("alice"))
        removed = database.remove_vault_item("species_snow_leopard", profile_id="alice")
        self.assertTrue(removed)
        self.assertNotIn("species_snow_leopard", database.get_vault_pib_ids("alice"))
        self.assertIn("species_snow_leopard", database.get_vault_pib_ids("bob"))
        # Idempotent remove stays safe; empty id returns False
        self.assertTrue(database.remove_vault_item("species_snow_leopard", profile_id="alice"))
        self.assertFalse(database.remove_vault_item("", profile_id="alice"))

    def test_sticky_nav_dark_mode_tts_and_vault_bridge(self):
        html_dark = thematic_assets.get_sticky_nav_and_scroll_bridge_html("📜 All Feed", scroll_nonce=5, dark_mode=True)
        self.assertIn("rgba(15, 23, 42, 0.94)", html_dark)
        self.assertIn("yt-tts-btn", html_dark)
        self.assertIn("yt_vault_op", html_dark)
        self.assertIn("vsync", html_dark)

    def test_wildlife_and_map_iframe_vault_sync_hooks(self):
        with patch.object(media_verifier, "fetch_wikipedia_hd_original", return_value="https://example.com/img.jpg"), \
             patch.object(config, "_get_secret", return_value=""), \
             patch.object(config, "GOOGLE_MAPS_API_KEY", ""):
            narrators = wildlife_habitat.get_forest_narrators()
            self.assertEqual(len(narrators), 8)
            for n in narrators:
                self.assertIn("vault_id", n)
                self.assertTrue(n["vault_id"].startswith("species_"))
            hab_html = wildlife_habitat.render_animated_wildlife_habitat_html(
                saved_vault_ids={"species_snow_leopard"},
                narrators_override=narrators,
            )
            self.assertIn("yt_vault_op", hab_html)
            self.assertIn("species_bengal_tiger", hab_html)

            data = interactive_map.get_map_data()
            map_html = interactive_map.get_interactive_map_html(map_data_override=data)
            self.assertIn("yt_vault_op", map_html)

    def test_sync_github_manifest_excludes_secrets_and_includes_tests(self):
        files = sync_github.get_files_to_sync()
        self.assertIn("web_app.py", files)
        self.assertIn("tests/test_app_suite.py", files)
        self.assertIn("static/manifest.webmanifest", files)
        self.assertIn("static/icons/apple-touch-icon.png", files)
        self.assertIn("render.yaml", files)
        self.assertNotIn(".env", files)
        self.assertNotIn(".streamlit/secrets.toml", files)


if __name__ == "__main__":
    unittest.main()
