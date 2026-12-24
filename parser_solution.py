import html

page = ''"
result_page = []
page_scan = False
author_scan = False

with open('huge_chat_export.html', 'r') as file:
    for i in file:
        if ( "Page" not in i and '<div class="t i">Author' not in i and not page_scan and not author_scan):
            continue

tag = False
text = ""

for j in i:
    if j == '<':
        tag = True
        continue
    elif j == '>':
        tag = False
        continue
    if not tag:
        text += j

text = html.unescape(text).strip()