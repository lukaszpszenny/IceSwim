#!/usr/bin/env python3
"""Generator stron HTML Ice Swim (PL główny + EN). Opcjonalne narzędzie dla autora:
gotowe pliki .html są w repo, strona działa bez żadnego buildu. Po edycji treści w tools/*.py uruchom:
    python tools/build_pages.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common
from home_a import hero_how
from home_b import demo_gallery
from home_c import home_tail, faq_ld
from pages_a import support, privacy
from pages_b import g1, g2
common.EXTRA_LD["home"] = faq_ld
common.build({"home": lambda: hero_how() + demo_gallery() + home_tail(), "support": support, "privacy": privacy, "g1": g1, "g2": g2})
