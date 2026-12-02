import csv
from datetime import datetime
from playwright.sync_api import sync_playwright


def run_accessibility_audit(url: str, output_csv: str = "audit_report.csv") -> None:
    findings = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="networkidle")

        html_lang = page.locator("html").get_attribute("lang")
        findings.append({
            "timestamp": timestamp,
            "url": url,
            "check_id": "WCAG-3.1.1",
            "rule": "Document Language Attribute",
            "status": "PASS" if html_lang and html_lang.strip() else "FAIL",
            "details": f"lang='{html_lang}'" if html_lang else "Missing lang attribute on <html>"
        })

        images = page.locator("img")
        missing_alt = 0
        for i in range(images.count()):
            alt = images.nth(i).get_attribute("alt")
            if alt is None:
                missing_alt += 1
        findings.append({
            "timestamp": timestamp,
            "url": url,
            "check_id": "WCAG-1.1.1",
            "rule": "Image Alt Text Presence",
            "status": "PASS" if missing_alt == 0 else "FAIL",
            "details": f"Checked {images.count()} images; {missing_alt} missing alt attribute"
        })

        buttons = page.locator("button")
        unlabeled_buttons = 0
        for i in range(buttons.count()):
            btn = buttons.nth(i)
            text = (btn.inner_text() or "").strip()
            aria_label = (btn.get_attribute("aria-label") or "").strip()
            aria_labelledby = (btn.get_attribute("aria-labelledby") or "").strip()
            if not (text or aria_label or aria_labelledby):
                unlabeled_buttons += 1
        findings.append({
            "timestamp": timestamp,
            "url": url,
            "check_id": "WCAG-4.1.2",
            "rule": "Accessible Button Labels",
            "status": "PASS" if unlabeled_buttons == 0 else "FAIL",
            "details": f"Checked {buttons.count()} buttons; {unlabeled_buttons} missing accessible name"
        })

        inputs = page.locator("input:not([type='hidden']):not([type='submit']):not([type='button'])")
        unlabeled_inputs = 0
        for i in range(inputs.count()):
            inp = inputs.nth(i)
            inp_id = inp.get_attribute("id")
            aria_label = (inp.get_attribute("aria-label") or "").strip()
            has_label = bool(inp_id and page.locator(f"label[for='{inp_id}']").count() > 0)
            if not (has_label or aria_label):
                unlabeled_inputs += 1
        findings.append({
            "timestamp": timestamp,
            "url": url,
            "check_id": "WCAG-1.3.1",
            "rule": "Form Input Label Association",
            "status": "PASS" if unlabeled_inputs == 0 else "FAIL",
            "details": f"Checked {inputs.count()} inputs; {unlabeled_inputs} missing associated label"
        })

        browser.close()

    with open(output_csv, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["timestamp", "url", "check_id", "rule", "status", "details"]
        )
        writer.writeheader()
        writer.writerows(findings)

    for item in findings:
        print(f"[{item['status']}] {item['check_id']} - {item['rule']}: {item['details']}")


if __name__ == "__main__":
    target_url = "https://www.w3.org/WAI/demos/bad/after/home.html"
    run_accessibility_audit(target_url)
