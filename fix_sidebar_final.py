with open(r'C:\xampp\htdocs\hasaki\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove the extra "Thoi Trang" section-label line and "Khac" section-label line
# Current wrong structure contains these two lines to remove:
bad1 = '                                <div class="mega-sidebar-item section-label">Th\u1eddi Trang</div>\n'
bad2 = '                                <div class="mega-sidebar-item section-label">Kh\u00e1c</div>\n'

removed = 0
if bad1 in content:
    content = content.replace(bad1, '', 1)
    removed += 1
    print("Removed duplicate Thoi Trang section-label")
else:
    print("bad1 not found, trying CRLF...")
    bad1b = bad1.replace('\n', '\r\n')
    if bad1b in content:
        content = content.replace(bad1b, '', 1)
        removed += 1
        print("Removed (CRLF) Thoi Trang section-label")

if bad2 in content:
    content = content.replace(bad2, '', 1)
    removed += 1
    print("Removed Khac section-label")
else:
    bad2b = bad2.replace('\n', '\r\n')
    if bad2b in content:
        content = content.replace(bad2b, '', 1)
        removed += 1
        print("Removed (CRLF) Khac section-label")

print(f"Total removed: {removed}")

# Also add bold styling to Thoi Trang / Gia Dung / Clinic / DermaHair sidebar items
# They should look bold like in the screenshot
bold_items = [
    ("onmouseenter=\"showMegaSubmenu('thoitrang')\">Th\u1eddi Trang",
     "onmouseenter=\"showMegaSubmenu('thoitrang')\" style=\"font-weight:bold;\">Th\u1eddi Trang"),
    ("onmouseenter=\"showMegaSubmenu('giadung')\">Gia D\u1ee5ng",
     "onmouseenter=\"showMegaSubmenu('giadung')\" style=\"font-weight:bold;\">Gia D\u1ee5ng"),
    ("onmouseenter=\"showMegaSubmenu('clinic')\">Hasaki Clinic",
     "onmouseenter=\"showMegaSubmenu('clinic')\" style=\"font-weight:bold;\">Hasaki Clinic"),
    ("onmouseenter=\"showMegaSubmenu('')\">DermaHair",
     "style=\"font-weight:bold;\">DermaHair"),
]

for old, new in bold_items:
    if old in content:
        content = content.replace(old, new, 1)
        print(f"Bolded: {new[:40]}")
    else:
        print(f"NOT FOUND: {old[:50]}")

with open(r'C:\xampp\htdocs\hasaki\index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("DONE")
