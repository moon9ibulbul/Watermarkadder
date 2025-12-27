
import os
from playwright.sync_api import sync_playwright

def verify_mobile_and_desktop():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # Path to the file
        file_path = os.path.abspath("watermarkadder.html")
        url = f"file://{file_path}"

        # --- Mobile Verification ---
        context_mobile = browser.new_context(
            viewport={"width": 375, "height": 812},
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1"
        )
        page_mobile = context_mobile.new_page()
        page_mobile.goto(url)

        # Check title wrapping (visual check via screenshot)
        # Check hidden shortcuts
        shortcuts_visible = page_mobile.is_visible(".keyboard-shortcuts")
        print(f"Mobile: Keyboard shortcuts visible? {shortcuts_visible}")

        # Check theme (dark mode default)
        bg_color = page_mobile.evaluate("getComputedStyle(document.body).backgroundColor")
        print(f"Mobile: Body background color: {bg_color}")
        # Dark mode background var(--background) is linear-gradient(#0f172a, #1e293b).
        # Computed style might return rgb() or gradient string depending on implementation.

        # Check theme button existence
        theme_btn_exists = page_mobile.locator(".theme-toggle").count() > 0
        print(f"Mobile: Theme toggle button exists? {theme_btn_exists}")

        # Expand Settings to see tabs and position grid
        # The settings panel is always visible in this html structure.
        # But Position grid is hidden by default (mode defaults to position? Let's check AppState)
        # AppState defaults to 'position', so position grid should be visible.

        page_mobile.screenshot(path="verification_mobile.png", full_page=True)
        context_mobile.close()

        # --- Desktop Verification ---
        context_desktop = browser.new_context(viewport={"width": 1920, "height": 1080})
        page_desktop = context_desktop.new_page()
        page_desktop.goto(url)

        # Check visible shortcuts
        shortcuts_visible_desktop = page_desktop.is_visible(".keyboard-shortcuts")
        print(f"Desktop: Keyboard shortcuts visible? {shortcuts_visible_desktop}")

        # Check theme button existence
        theme_btn_exists_desktop = page_desktop.locator(".theme-toggle").count() > 0
        print(f"Desktop: Theme toggle button exists? {theme_btn_exists_desktop}")

        page_desktop.screenshot(path="verification_desktop.png", full_page=True)
        context_desktop.close()

        browser.close()

if __name__ == "__main__":
    verify_mobile_and_desktop()
