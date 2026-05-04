#!/usr/bin/env python3
"""Post-process pandoc HTML output for PDF generation."""

import re
import sys

with open("whitepaper_raw.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Remove pandoc's auto-generated title block header (redundant with the H1 in content)
html = re.sub(
    r'<header id="title-block-header">.*?</header>\s*',
    '',
    html,
    flags=re.DOTALL
)

# 2. Add page-break-before to Part II through Part VI h2 headers
#    These have id patterns like "part-ii-...", "part-iii-...", etc.
def add_part_break(m):
    tag_open = m.group(1)
    attrs = m.group(2)
    content = m.group(3)
    # Add class="part-break" if not already present
    if 'class=' in attrs:
        attrs = attrs.replace('class="', 'class="part-break ')
    else:
        attrs = attrs + ' class="part-break"'
    return f'<{tag_open}{attrs}>{content}'

# Match h2 tags whose id starts with "part-ii", "part-iii", "part-iv", "part-v-", "part-vi"
html = re.sub(
    r'<(h2)((?:[^>]*?)id="part-(?:ii|iii|iv|v[i-]|vi)[^"]*"(?:[^>]*)?)>(.*?)</h2>',
    lambda m: f'<h2{m.group(2)} class="part-break">{m.group(3)}</h2>',
    html,
    flags=re.DOTALL
)

# Also add page break before Conclusion and Data Reference sections
for section_id in ["conclusion", "data-reference-table"]:
    html = re.sub(
        rf'(<h2)([^>]*id="{section_id}"[^>]*>)',
        r'<h2 class="part-break"\2',
        html
    )

# 3. Improve the cover page: wrap the title block in a styled div
#    The cover block is: h1 + h2 + p (metadata) + hr
html = re.sub(
    r'(<h1 id="the-coming-storm">.*?</h1>\s*<h2[^>]*>.*?</h2>\s*<p>.*?</p>\s*<hr\s*/>)',
    r'<div class="cover-block">\1</div>',
    html,
    flags=re.DOTALL
)

# 4. Add cover-block styling inline (supplement the CSS)
cover_style = """
<style>
  .cover-block {
    padding-bottom: 8pt;
  }
  .cover-block h1 {
    margin-top: 32pt;
  }
  /* Hide the pandoc title we already removed, safety net */
  header#title-block-header { display: none; }

  /* Page break before part sections */
  h2.part-break {
    page-break-before: always;
    margin-top: 0;
    padding-top: 8pt;
  }

  /* Source documents section - compact */
  #source-documents-research-base + table td,
  #source-documents-research-base + table th {
    font-size: 8pt;
    padding: 3pt 6pt;
  }
</style>
"""
html = html.replace('</head>', cover_style + '\n</head>')

# 5. Write cleaned HTML
with open("whitepaper.html", "w", encoding="utf-8") as f:
    f.write(html)

print("HTML written to whitepaper.html")
