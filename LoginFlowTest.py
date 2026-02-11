from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)   # set True for CI
        page = browser.new_page()

        # 1️⃣ Open the site
        page.goto("https://ecommercebs.vercel.app/")

        # 2️⃣ Click on Login button/link
        page.click("button[id='login']")

        # 3️⃣ Enter credentials (update these with real ones)
        page.fill("input[id='email']", "yasihere@gmail.com")
        page.fill("input[id='password']", "Test123#")

        # 4️⃣ Click Submit
        page.click("button:has-text('Sign In')")

        # 5️⃣ Assert that Profile link appears after login
        page.wait_for_selector("text=Profile", timeout=10000)

        assert page.is_visible("text=Profile"), "Login failed — Profile link not visible"

        print("✅ Login successful — Profile link is visible!")

        browser.close()