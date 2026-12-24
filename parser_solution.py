import html

page = "" #intialize page variable to store the current page number
result_page = [] #result_page list to store the page numbers
page_scan = False #initilaze page_scan variable to check if the page number is found or not
author_scan = False #initilaze author_scan variable to check if the author name is found or not

#open the html file and read line by line
with open('huge_chat_export.html', 'r', encoding='utf-8') as file:
    for i in file:
    #using conditional statements to check if the line contains the page number or author name, and if not, continue to the next line
        if ("Page" not in i and '<div class="t i">Author' not in i
                and not page_scan and not author_scan):
            continue
# limit the text to only the content outside of HTML tags < .... >
        tag = False
        text = ""
#check the tag in the line of the ones with the page number and author name, and extract the text outside of the tags
        for j in i:
            if j == '<':
                tag = True
                continue 
            elif j == '>':
                tag = False
                continue
            elif not tag:
                text += j
       # print(text) #checking if the correct line is being extracted from the html file
#using unescape to remove whitespace and &amp:
        text = html.unescape(text).strip()

        # Find the page number first from the text 
        #example print of first one: Page 1AuthorDr. Helena 1Kovacs (Research Lead)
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
            name, separate, rest = text.partition(" ( ")
            name = name.replace(page, "")
            author = name + separate + rest

            # Print only after the author has been found.
            if page not in result_page:
                print(f"Page Number: {page} Author: {author}")
                result_page.append(page)

            author_scan = False
