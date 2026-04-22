import re

with open(r'C:\xampp\htdocs\hasaki\index.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Fix the Thoi Trang sidebar item - find it in context
old = "onmouseenter=\"showMegaSubmenu('')\">Th\u1eddi Trang <i"
new = "onmouseenter=\"showMegaSubmenu('thoitrang')\">Th\u1eddi Trang <i"

if old in c:
    c = c.replace(old, new, 1)
    print("Fixed Thoi Trang")
else:
    # Find all empty submenu calls
    matches = [m.start() for m in re.finditer(r"showMegaSubmenu\(''\)", c)]
    print(f"Found {len(matches)} empty handlers")
    for m in matches:
        print(repr(c[m-20:m+60]))

with open(r'C:\xampp\htdocs\hasaki\index.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Done")
