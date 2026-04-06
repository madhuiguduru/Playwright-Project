from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://www.demoblaze.com/")
    page.locator('//a[@id="login2"]').click()
    page.wait_for_timeout(4000)
    page.locator('//input[@id="loginusername"]').fill('Madhuvamsi')
    page.locator('//input[@id="loginpassword"]').fill('Madhu@09')
    page.wait_for_timeout(16000)
    page.locator('//button[@onclick="logIn()"]').click()
    page.wait_for_timeout(4000)
    page.locator('//a[text()="Samsung galaxy s6"]').click()
    page.wait_for_timeout(4000)
    page.locator('//a[@onclick="addToCart(1)"]').click()
    page.wait_for_timeout(5000)
    