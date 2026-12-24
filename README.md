# HTML Page Author Parser

This Python script extracts the page number and header author from a large HTML chat export. It preserves the author's name and role, decodes HTML entities, and removes page-number artifacts from names.

The solution uses `for` loops and `if` statements without regular expressions or external packages. It reads one line at a time instead of loading the entire file into memory.

## How to run

1. Install Python 3.
2. Put `huge_chat_export.html` in the same folder as `parser_solution.py`.
3. Open a terminal in that folder and run:

```bash
python3 parser_solution.py
```

Example output:

```text
Page Number: 1 Author: Dr. Helena Kovacs (Research Lead)
Page Number: 2 Author: Marcus Chen-Williams (Senior Engineer)
```

## How the solution works

1. **Skip unrelated lines.** If a line contains neither `Page` nor the header `Author` marker, skip it unless the script is waiting for a page number or author on the next line.
2. **Remove HTML tags.** Loop through each character. When `<` appears, set `tag` to `True` and stop collecting text. When `>` appears, set it to `False`. Keep only characters outside tags.
3. **Decode HTML entities.** `html.unescape()` converts text such as `&amp;` to `&`. `strip()` removes spaces and newlines from the beginning and end.
4. **Read the page number.** Collect the digits after `Page`. If the number is on the next line, `page_scan` remembers to read it there.
5. **Read the header author.** Look specifically for `<div class="t i">Author`. This excludes chat posters inside `<div class="author">` blocks. If the name is on the next line, `author_scan` remembers to read it there.
6. **Clean the name.** `partition(" (")` separates the name from the role. Remove the page number from the name, then join the name and role again. For example, `Marcus 2Chen-Williams (Senior Engineer)` becomes `Marcus Chen-Williams (Senior Engineer)`.
7. **Print each page once.** Store printed page numbers in `result_page` to avoid duplicate output.

## Main variables

| Variable | Purpose |
| --- | --- |
| `page` | Stores the current page number as text. |
| `result_page` | Stores page numbers already printed. |
| `page_scan` | Remembers that a page number is expected on the next nonempty line. |
| `author_scan` | Remembers that an author's name is expected. |
| `tag` | Tracks whether the current character is inside an HTML tag. |
| `text` | Stores text collected outside HTML tags. |

## Scope

This script is designed for the supplied export's header format, including nested tags around page numbers and names on a following line. It is not a general HTML parser: the header marker must match the spelling and spacing used in the code, and tags must not span multiple lines. The name cleanup assumes occurrences of the current page number in a name are artifacts.
