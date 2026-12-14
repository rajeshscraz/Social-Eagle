from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

URL = "https://www.accuweather.com/en/in/bangalore/204108/weather-forecast/204108"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Navigate once inside the active `with` block
    page.goto(URL, wait_until="domcontentloaded")
    page.keyboard.press("PageDown")
    page.screenshot(path="accuweather.png")

    # Clicking (update selector to match the actual link/button on the page)
    try:
        page.locator("text=Hourly").first.click(timeout=5000)
        page.screenshot(path="full_forecast.png")
    except PlaywrightTimeoutError:
        print("Could not find 'Hourly' element within timeout; skipping click.")

    # Typing & pressing Enter (update input[name='q'] if your target page has a search input)
    search_input = page.locator("input[name='q']")
    if search_input.count() > 0:
        search_input.first.fill("Playwright")
        search_input.first.press("Enter")
        page.screenshot(path="search_results.png")

        # Waiting for elements
        try:
            page.wait_for_selector("text=Playwright", timeout=5000)
            page.screenshot(path="playwright_results.png")
        except PlaywrightTimeoutError:
            print("Timed out waiting for 'Playwright' in results.")
    else:
        print("No input[name='q'] found on this page; skipping typing/search steps.")

    # Extracting text
    title = page.title()
    print(f"Page title: {title}")

    # Close browser while still inside the `with` block
    browser.close()