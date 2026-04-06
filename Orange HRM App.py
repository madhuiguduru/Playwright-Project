from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")  # For navigating to the URL
    page.wait_for_timeout(5000)

    # Login
    page.locator('//input[@name="username"]').fill('Admin')
    page.locator('//input[@name="password"]').fill('admin123')
    page.locator('//button[@type="submit"]').click()
    page.wait_for_timeout(5000)

    # Navigation Methods
    page.go_back()
    page.wait_for_timeout(5000)
    page.go_forward()
    page.wait_for_timeout(5000)
    page.reload()
    page.wait_for_timeout(5000)