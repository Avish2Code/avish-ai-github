from pathlib import Path
import argparse

from playwright.sync_api import sync_playwright
from app import WHATSAPP_CONTACT

PROFILE_DIR = Path(__file__).resolve().parent / "whatsapp_profile"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--draft",
        required=True,
        help="Reply text to place in WhatsApp without sending",
    )
    args = parser.parse_args()
    reply = args.draft.strip()

    if not reply:
        print("Empty reply; nothing to prepare.")
        return 1

    if not WHATSAPP_CONTACT:
        print("Set the WHATSAPP_CONTACT environment variable before starting Avish AI.")
        return 1

    with sync_playwright() as playwright:
        context = playwright.chromium.launch_persistent_context(
            user_data_dir=str(PROFILE_DIR),
            headless=False,
        )

        try:
            page = context.pages[0] if context.pages else context.new_page()

            page.goto(
                "https://web.whatsapp.com/",
                wait_until="domcontentloaded",
            )

            print("Waiting for WhatsApp Web to load...")
            page.locator("#pane-side").wait_for(timeout=120000)

            # Search for the configured contact.
            search = page.get_by_role(
                "textbox",
                name="Search or start a new chat",
            )
            search.fill(WHATSAPP_CONTACT)
            page.wait_for_timeout(2000)

            # Use the first result in the chat list, as in your working script.
            results = page.locator("#pane-side").get_by_text(
                WHATSAPP_CONTACT,
                exact=True,
            )

            if results.count() == 0:
                print("No matching contact found. Draft not prepared.")
                return 1

            results.first.click()
            page.wait_for_timeout(1200)

            # Locate the message composer, not the search box.
            composer = page.locator(
                '#main footer [contenteditable="true"][role="textbox"]'
            )

            composer.wait_for(timeout=15000)
            composer.fill(reply)

            print(f"Prepared a draft for {WHATSAPP_CONTACT!r}.")
            print("The reply has NOT been sent.")
            print("Review it in WhatsApp and press Send manually.")

            # Keep the browser open so you can review the draft.
            input("Press Enter here to close the browser after reviewing...")

            return 0

        except Exception as exc:
            print(f"Could not prepare the WhatsApp draft: {exc}")
            return 1

        finally:
            context.close()


if __name__ == "__main__":
    raise SystemExit(main())
