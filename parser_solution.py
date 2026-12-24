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

#find the page number first
if text.startswith("Page"):
    page = ""
    next_page = text[4:].strip()
    for k in next_page:
        if k.isdigit():
            page += k
        else:
            break

        page_scan = page == ""

elif page_scan and text:
    for k in text:
        if k.isdigit():
            page += k
        else:
            break

        