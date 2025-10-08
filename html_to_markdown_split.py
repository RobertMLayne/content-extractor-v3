import os
from bs4 import BeautifulSoup
from markdownify import markdownify as md

def split_markdown(markdown_text, parts=5):
    lines = markdown_text.split('\n')
    avg_len = len(lines) // parts
    splits = []
    for i in range(parts):
        start = i * avg_len
        end = (i + 1) * avg_len if i < parts - 1 else len(lines)
        splits.append('\n'.join(lines[start:end]))
    return splits

def convert_html_to_md_files(input_html, output_dir, parts=5):
    os.makedirs(output_dir, exist_ok=True)

    with open(input_html, 'r', encoding='utf-8') as file:
        soup = BeautifulSoup(file, 'lxml')

    markdown_text = md(str(soup), heading_style="ATX")

    markdown_parts = split_markdown(markdown_text, parts)

    for idx, part in enumerate(markdown_parts, 1):
        file_path = os.path.join(output_dir, f'chat_part_{idx}.md')
        with open(file_path, 'w', encoding='utf-8') as md_file:
            md_file.write(part)
        print(f'Written: {file_path}')

if __name__ == '__main__':
    input_html = r"C:\dev\projects\content_extractor\chat.html"
    output_dir = r"C:\dev\projects\content_extractor\markdown_output"
    convert_html_to_md_files(input_html, output_dir, parts=5)
