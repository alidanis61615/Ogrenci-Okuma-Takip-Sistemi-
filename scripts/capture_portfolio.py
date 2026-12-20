"""Capture proof from the actual app in Chromium, never generate mockups."""
import hashlib
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

OUT = Path("docs/media/v1.3.0")
OUT.mkdir(parents=True, exist_ok=True)
URL = "http://127.0.0.1:8765/"
images = {}
checks = []

def snap(page, name, selector=None):
    page.locator("body").evaluate("(el) => document.activeElement?.blur()")
    path = OUT / (name + ".jpg")
    if selector:
        page.locator(selector).screenshot(path=str(path), type="jpeg", quality=88, animations="disabled")
    else:
        page.screenshot(path=str(path), type="jpeg", quality=88, animations="disabled")
    images[path.name] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size,
                         "viewport": page.viewport_size, "selector": selector}

def open_demo(browser, viewport, mobile=False):
    context = browser.new_context(viewport=viewport, device_scale_factor=1, locale="tr-TR", timezone_id="Europe/Istanbul", is_mobile=mobile, has_touch=mobile)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("dialog", lambda dialog: dialog.accept())
    page.goto(URL)
    page.locator("#demoBtn").click()
    expect(page.locator("#studentCount")).to_have_text("3")
    expect(page.locator("#bookCount")).to_have_text("3")
    return context, page, errors

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context, page, errors = open_demo(browser, {"width": 1440, "height": 1000})
    page.evaluate("window.scrollTo({top:0,behavior:'instant'})")
    snap(page, "dashboard")
    page.locator("#chartRange").select_option("30")
    expect(page.locator("#chart .day")).to_have_count(30)
    page.locator("#chartRange").select_option("7")
    expect(page.locator("#chart .day")).to_have_count(7)
    checks.append("7/30 day chart")
    page.locator("#students .entry .secondary").first.click()
    page.locator("#studentName").fill("Ada Örnek")
    page.locator("#studentSave").click()
    expect(page.locator("#students")).to_contain_text("Ada Örnek")
    page.locator("#books .entry .secondary").first.click()
    page.locator("#bookTitle").fill("Örnek Kitap")
    page.locator("#bookSave").click()
    expect(page.locator("#books")).to_contain_text("Örnek Kitap")
    page.locator("#readingStudent").select_option(index=1)
    page.locator("#readingBook").select_option(index=1)
    page.locator("#readingPages").fill("42")
    page.locator("#readingMinutes").fill("35")
    page.locator("#readingSave").click()
    page.locator("#filterQuery").fill("Ada Örnek")
    expect(page.locator("#readings")).to_contain_text("42 sayfa")
    page.locator("#recentFilter").click()
    expect(page.locator("#filterFrom")).not_to_have_value("")
    page.locator("#readings .entry").filter(has_text="42 sayfa").locator(".secondary").click()
    page.locator("#readingPages").fill("45")
    page.locator("#readingSave").click()
    expect(page.locator("#readings")).to_contain_text("45 sayfa")
    page.reload()
    page.locator("#filterQuery").fill("Ada Örnek")
    expect(page.locator("#readings")).to_contain_text("45 sayfa")
    with page.expect_download() as download:
        page.locator("#filteredCsvBtn").click()
    assert "okutrack-filtreli" in download.value.suggested_filename
    with page.expect_download() as download:
        page.locator("#exportBtn").click()
    assert download.value.suggested_filename.endswith(".json")
    checks += ["student and book edit", "reading create and edit", "filter presets", "reload persistence", "CSV and JSON downloads"]
    page.locator("#resetFilters").click()
    page.locator("#filterQuery").fill("Ada Örnek")
    snap(page, "records", "#records")
    page.locator("#analysisStudent").select_option(index=1)
    expect(page.locator("#analysisPages")).not_to_have_text("0")
    snap(page, "student-analysis", "#insights")
    assert not errors, errors
    context.close()

    context, page, errors = open_demo(browser, {"width": 390, "height": 844}, mobile=True)
    page.evaluate("window.scrollTo({top:0,behavior:'instant'})")
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "mobile width overflow"
    snap(page, "mobile-dashboard")
    page.locator("#chartRange").select_option("30")
    expect(page.locator("#chart .day")).to_have_count(30)
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "mobile chart overflow"
    page.locator("#chartRange").select_option("7")
    snap(page, "mobile-goal", ".dashboard-grid")
    assert not errors, errors
    checks += ["390px mobile layout", "no uncaught JavaScript errors"]
    context.close()
    verification = {"version":"1.3.0", "source_commit":os.environ.get("GITHUB_SHA"), "run_id":os.environ.get("GITHUB_RUN_ID"),
                    "browser":"Chromium " + browser.version, "source":"locally served repository via Playwright", "test_data":"fictional demo data only",
                    "checks":checks, "screenshots":images}
    (OUT / "verification.json").write_text(json.dumps(verification, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    browser.close()
