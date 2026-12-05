"""Send the submission email through a visible Playwright browser.

You sign in once, in a window you can see; the script then composes and sends the
mail from your account. The profile is kept, so a later run skips the sign-in.

Run:  python send_via_browser.py
      python send_via_browser.py --preview      (stop before pressing Send)
"""
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout

REPO = pathlib.Path(r"D:\ConferenceMaths")
PDF = REPO / "paper.pdf"
LETTER = REPO / "submission-email.txt"
PROFILE = pathlib.Path(r"C:\Users\TOSHIBA\AppData\Local\Temp\opencode\mail-profile")

TO = "nmcmathsprog@gmail.com"
SUBJECT = "Submission - Journal of Mathematical Sciences, Vol. 8 Issue 1"

preview = "--preview" in sys.argv


def body_text() -> str:
    raw = LETTER.read_text(encoding="utf-8")
    lines = raw.splitlines()
    if lines and lines[0].strip().upper().startswith("TO:"):
        sep = next(i for i, l in enumerate(lines) if not l.strip())
        return "\n".join(lines[sep:]).lstrip()
    return raw


def main():
    body = body_text()
    PROFILE.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            user_data_dir=str(PROFILE),
            headless=False,
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"],
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://mail.google.com", wait_until="domcontentloaded")

        print("A browser window is open. Sign in to jzbannister@atbu.edu.ng.", flush=True)
        print("Waiting up to 8 minutes for the inbox...", flush=True)

        deadline = time.time() + 8 * 60
        last_note = 0.0
        while time.time() < deadline:
            pages = [q for q in ctx.pages if not q.is_closed()]
            if not pages:
                print("the browser window was closed before sign-in", flush=True)
                return
            page = pages[-1]
            try:
                url = page.url
            except Exception:
                page.wait_for_timeout(2000)
                continue
            if time.time() - last_note > 10:
                print(f"  ... {url[:90]}", flush=True)
                last_note = time.time()
            if "mail.google.com/mail" in url and "signin" not in url:
                page.wait_for_timeout(4000)   # let the app finish drawing
                break
            page.wait_for_timeout(2000)
        else:
            print("timed out waiting for sign-in", flush=True)
            ctx.close()
            return

        print("signed in; composing", flush=True)

        # Gmail's compose control is a div with role=button whose accessible name is
        # "Compose". The old div[gh='cm'] selector no longer matches.
        compose = page.get_by_role("button", name="Compose")
        if compose.count() == 0:
            compose = page.locator("div[role='button']:has-text('Compose')")
        compose.first.click()
        page.wait_for_selector("input[name='subjectbox']", timeout=30000)

        # recipients
        to_box = page.locator("input[aria-label*='To recipients'], input[peoplekit-id], textarea[name='to']").first
        to_box.click()
        to_box.fill(TO)
        page.keyboard.press("Enter")
        page.wait_for_timeout(1000)

        # subject
        subj = page.locator("input[name='subjectbox']").first
        subj.fill(SUBJECT)

        # body
        bodybox = page.locator("div[aria-label='Message Body'], div[role='textbox'][contenteditable='true']").first
        bodybox.click()
        bodybox.press("Control+a")
        bodybox.press("Delete")
        bodybox.fill(body)

        # attachment
        page.set_input_files("input[type='file']", str(PDF))
        page.wait_for_timeout(4000)
        print("attached", PDF.name, flush=True)

        if preview:
            print("--preview: stopping before Send. Review the window.", flush=True)
            page.wait_for_timeout(120000)
            ctx.close()
            return

        before = REPO / "gmail_before_send.png"
        page.screenshot(path=str(before), scale="css")
        print("composed; screenshot:", before, flush=True)

        send = page.get_by_role("button", name="Send")
        if send.count() == 0:
            send = page.locator("div[role='button'][aria-label*='Send']")
        send.last.click()
        page.wait_for_timeout(5000)

        print("SEND CLICKED", flush=True)
        shot = REPO / "gmail_after_send.png"
        page.screenshot(path=str(shot), scale="css")
        print("screenshot:", shot, flush=True)
        ctx.close()


if __name__ == "__main__":
    main()
