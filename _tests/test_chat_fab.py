import re

from playwright.sync_api import expect

from conftest import real_errors

FAB = "#pm-chat-fab"


def test_fab_shows_label_and_icon(page, base_url, console_errors):
    page.goto(base_url + "/")
    fab = page.locator(FAB)
    expect(fab.locator(".pm-fab-kicker")).to_have_text("포트폴리오 어시스턴트")
    expect(fab.locator(".pm-fab-title")).to_have_text("포트폴리오에 대해 물어보기")
    expect(fab.locator(".pm-fab-title")).to_be_visible()
    icon = fab.locator("img")
    expect(icon).to_have_attribute("alt", "")
    page.wait_for_function("document.querySelector('#pm-chat-fab img').naturalWidth > 0")
    box = fab.bounding_box()
    # 글꼴에 따라 글자 폭이 달라지므로, 둥근 버튼(60px)보다 뚜렷이 넓은지만 본다.
    assert box["width"] > 150 and 56 <= box["height"] <= 64
    assert real_errors(console_errors) == []


def test_fab_icon_loads_on_project_page(page, base_url):
    page.goto(base_url + "/projects/portfolio-agent/")
    page.wait_for_function("document.querySelector('#pm-chat-fab img').naturalWidth > 0")


def test_fab_still_opens_and_closes_chat(page, base_url):
    page.goto(base_url + "/")
    page.locator(FAB).click()
    expect(page.locator("#pm-chat-popup")).to_have_class(re.compile(r"\bpm-open\b"))
    expect(page.locator(FAB)).to_have_attribute("aria-expanded", "true")
    page.locator("#pm-chat-close").click()
    expect(page.locator("#pm-chat-popup")).not_to_have_class(re.compile(r"\bpm-open\b"))


def test_fab_is_a_round_button_on_narrow_screen(browser, base_url):
    ctx = browser.new_context(viewport={"width": 390, "height": 800})
    try:
        page = ctx.new_page()
        page.goto(base_url + "/")
        fab = page.locator(FAB)
        expect(fab.locator(".pm-fab-title")).to_be_hidden()
        box = fab.bounding_box()
        assert 56 <= box["width"] <= 64 and abs(box["width"] - box["height"]) < 1
        expect(fab).to_have_attribute("aria-label", "포트폴리오 어시스턴트 열기")
    finally:
        ctx.close()
