from playwright.sync_api import sync_playwright
import sys

def render_html(input_path, output_path):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f'file:///{input_path}')
        page.wait_for_load_state('networkidle')
        content = page.content()
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        browser.close()

if __name__ == "__main__":
    input_html = r"C:/dev/projects/content_extractor/chat.html"
    output_html = r"C:/dev/projects/content_extractor/rendered_chat.html"
    render_html(input_html, output_html)
    print(f'Rendered HTML saved to {output_html}')
