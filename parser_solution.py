import html

page = ""
result_page = []
page_scan = False
author_scan = False

with open('huge_chat_export.html', 'r', encoding='utf-8') as file:
    for i in file:
        if ("Page" not in i and '<div class="t i">Author' not in i
                and not page_scan and not author_scan):
            continue

        tag = False
        text = ""

        for j in i:
            if j == '<':
                tag = True
            elif j == '>':
                tag = False
            elif not tag:
                text += j

        text = html.unescape(text).strip()

        # Find the page number first.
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
            page_scan = False

        # Read the author header, including names on the next line.
        if '<div class="t i">Author' in i:
            text = text.split("Author", 1)[1].strip()
            author_scan = True

        if author_scan and text and page:
            name, separate, rest = text.partition(" (")
            name = name.replace(page, "")
            author = name + separate + rest

            # Print only after the author has been found.
            if page not in result_page:
                print(f"Page Number: {page} Author: {author}")
                result_page.append(page)

            author_scan = False
