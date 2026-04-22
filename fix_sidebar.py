with open(r'C:\xampp\htdocs\hasaki\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix sidebar items: update the empty '' calls to the correct IDs
replacements = [
    # Nuoc Hoa
    ("onmouseenter=\"showMegaSubmenu('')\">N\u01b0\u1edbc Hoa", "onmouseenter=\"showMegaSubmenu('nuochoa')\">N\u01b0\u1edbc Hoa"),
    # Thuc Pham Chuc Nang
    ("onmouseenter=\"showMegaSubmenu('')\">Th\u1ef1c Ph\u1ea9m Ch\u1ee9c N\u0103ng", "onmouseenter=\"showMegaSubmenu('tpcn')\">Th\u1ef1c Ph\u1ea9m Ch\u1ee9c N\u0103ng"),
    # Thoi Trang (the second one, under "Thoi Trang" section header)
    ("onmouseenter=\"showMegaSubmenu('')\">Th\u1eddi Trang <i class=\"fas fa-chevron-right\"></i></div>", "onmouseenter=\"showMegaSubmenu('thoitrang')\">Th\u1eddi Trang <i class=\"fas fa-chevron-right\"></i></div>"),
    # Gia Dung
    ("onmouseenter=\"showMegaSubmenu('')\">Gia D\u1ee5ng", "onmouseenter=\"showMegaSubmenu('giadung')\">Gia D\u1ee5ng"),
    # Hasaki Clinic
    ("onmouseenter=\"showMegaSubmenu('')\">Hasaki Clinic", "onmouseenter=\"showMegaSubmenu('clinic')\">Hasaki Clinic"),
]

for old, new in replacements:
    if old in content:
        content = content.replace(old, new, 1)
        print(f"Fixed: {new[:50]}")
    else:
        print(f"NOT FOUND: {old[:60]}")

with open(r'C:\xampp\htdocs\hasaki\index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("DONE")
