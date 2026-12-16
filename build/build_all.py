#!/usr/bin/env python3
"""Regenerate the whole site. Run from anywhere:  python3 build/build_all.py"""
import runpy, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for mod in ("build_site", "build_about", "build_products", "build_404", "build_privacy", "build_legal", "build_find_key", "build_pricing", "build_download", "build_update", "build_tips", "build_redirects", "build_ltc", "build_seo"):
    print(f"--- {mod} ---")
    runpy.run_path(str(HERE / f"{mod}.py"), run_name="__main__")
# build_beta and build_sr_beta are off (operator, 16 Dec 2026: "un-publish the beta pages too"):
# /cc-beta, /cr-beta and /sr-beta redirect to the product pages, in build_redirects.
print("done.  (run build_og.py separately to regenerate the share image)")
