from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("file:///app/client/dist/index.html")
    page.get_by_role("link", name="Map Importer").click()
    page.get_by_role("textbox", name="File URL").fill("https://ourworldindata.org/grapher/co2-emissions-by-fuel-line\nhttps://ourworldindata.org/grapher/forest-area-as-share-of-land-area")
    page.screenshot(path="jules-scratch/verification/verification.png")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)