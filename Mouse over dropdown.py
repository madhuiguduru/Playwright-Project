from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://uncodemy.com/")
    page.locator("//span[@id='categoriesBtn']").hover()
    page.wait_for_timeout(3000)
    FS=page.locator("//a[text()='Full-Stack-Development']")
    DS=page.locator("//a[text()='Data Science']")
    ST=page.locator("(//a[text()='Software Testing'])[1]")
    CT=page.locator("//a[text()='Cloud Tools']")
    DM=page.locator("(//a[text()='Digital Marketing'])[1]")
    JT=page.locator("//a[text()='Java Technology+']")
    NS=page.locator("//a[text()='Network & Security']")
    PL=page.locator("//a[text()='Programming Language']")
    CD=page.locator("//a[text()='CAD Training']")
    GD=page.locator("(//a[text()='Graphic Designing'])[1]")
    List=[FS,DS,ST,CT,DM,JT,NS,PL,CD,GD]
    for i in List:
        i.hover()
        page.wait_for_timeout(2000)

FSWNJ=page.locator("//a[text()='Full Stack with NodeJs']")
