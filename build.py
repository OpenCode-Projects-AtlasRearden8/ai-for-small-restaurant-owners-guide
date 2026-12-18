#!/usr/bin/env python3
"""
Static HTML site generator for AI for Small Restaurant Owners Guide.
Converts markdown docs to HTML with navigation.
"""

import os
import sys
import markdown
from pathlib import Path

DOCS_DIR = Path("docs")
OUTPUT_DIR = Path("site")
TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} — AI for Small Restaurant Owners</title>
    <style>
        * {{ box-sizing: border-box; }}
        body {{ font-family: system-ui, -apple-system, sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 2rem; color: #333; }}
        header {{ border-bottom: 2px solid #e0e0e0; padding-bottom: 1rem; margin-bottom: 2rem; }}
        h1 {{ color: #2c3e50; margin-top: 0; }}
        h2 {{ color: #34495e; margin-top: 2rem; }}
        h3 {{ color: #34495e; }}
        a {{ color: #2980b9; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        nav a {{ margin-right: 1rem; font-weight: 500; }}
        nav a.current {{ color: #2c3e50; pointer-events: none; }}
        .checklist {{ background: #f8f9fa; border-left: 4px solid #2980b9; padding: 1rem; margin: 1rem 0; }}
        .checklist input[type="checkbox"] {{ margin-right: 0.5rem; }}
        pre {{ background: #f8f9fa; padding: 1rem; overflow-x: auto; border-radius: 4px; }}
        code {{ background: #f8f9fa; padding: 0.2rem 0.4rem; border-radius: 3px; }}
        pre code {{ background: none; padding: 0; }}
        blockquote {{ border-left: 4px solid #e0e0e0; margin: 1rem 0; padding-left: 1rem; color: #666; }}
        footer {{ margin-top: 3rem; padding-top: 1rem; border-top: 1px solid #e0e0e0; font-size: 0.875rem; color: #666; }}
        .prompt {{ background: #fff3cd; border-left: 4px solid #ffc107; padding: 1rem; margin: 1rem 0; font-family: monospace; white-space: pre-wrap; }}
    </style>
</head>
<body>
    <header>
        <h1>AI for Small Restaurant Owners</h1>
        <nav>{nav}</nav>
    </header>
    <main>
        {content}
    </main>
    <footer>
        <p>Part of "AI for Small Restaurant Owners" by Asdale Dynamics, LLC.</p>
        <p>Copyright (c) 2026 Asdale Dynamics, LLC. MIT License.</p>
    </footer>
</body>
</html>
"""

def generate_nav(current_file=None):
    """Generate navigation HTML."""
    pages = [
        ("index.md", "Home"),
        ("menus.md", "Menus"),
        ("reviews.md", "Reviews"),
        ("inventory.md", "Inventory"),
        ("scheduling.md", "Scheduling"),
        ("social.md", "Social Posts"),
    ]
    links = []
    for filename, title in pages:
        href = filename.replace(".md", ".html")
        if filename == current_file:
            links.append(f'<a href="{href}" class="current">{title}</a>')
        else:
            links.append(f'<a href="{href}">{title}</a>')
    return "".join(links)

def convert_md_to_html(md_file):
    """Convert a markdown file to HTML."""
    with open(md_file, "r") as f:
        md_content = f.read()
    
    html_content = markdown.markdown(
        md_content,
        extensions=["fenced_code", "tables", "toc"]
    )
    
    title = md_file.stem.replace("_", " ").replace("-", " ").title()
    if md_file.name == "index.md":
        title = "Home"
    
    nav = generate_nav(md_file.name)
    full_html = TEMPLATE.format(title=title, nav=nav, content=html_content)
    
    output_file = OUTPUT_DIR / md_file.with_suffix(".html").name
    with open(output_file, "w") as f:
        f.write(full_html)
    
    print(f"Generated: {output_file}")

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    
    md_files = sorted(DOCS_DIR.glob("*.md"))
    if not md_files:
        print("No markdown files found in docs/")
        sys.exit(1)
    
    for md_file in md_files:
        convert_md_to_html(md_file)
    
    print(f"\nDone! Open {OUTPUT_DIR}/index.html in your browser.")

if __name__ == "__main__":
    main()