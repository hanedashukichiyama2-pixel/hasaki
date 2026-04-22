import glob
import codecs
import re

files = glob.glob(r'C:\xampp\htdocs\hasaki\*.html')
for filename in files:
    with codecs.open(filename, 'r', 'utf-8') as f:
        html = f.read()

    # 1. Add Promo Img to each submenu
    # A submenu looks like:
    # <div class="mega-submenu" id="mega-banhkeo">
    #   ...
    # </div>
    
    # We will find all <div class="mega-submenu" id="mega-..."> blocks and insert the promo img right before the closing </div>
    # Using a simple function replacement so we can insert contextual images if needed
    
    def add_promo_and_links(match):
        content = match.group(0)
        # Parse out the ID
        id_match = re.search(r'id="([^"]+)"', content)
        menu_id = id_match.group(1) if id_match else "promo"
        
        # Determine image text based on menu ID
        img_map = {
            'mega-douong': 'https://placehold.co/220x280/e8f0e9/326e51?text=SALE+DO+UONG',
            'mega-banhkeo': 'https://placehold.co/220x280/fff3e0/e65100?text=SALE+BANH+KEO',
            'mega-giavi': 'https://placehold.co/220x280/ffebee/b71c1c?text=GIA+VI+HOT',
            'mega-giadinh': 'https://placehold.co/220x280/e0f7fa/006064?text=NHA+CUA',
            'mega-canhan': 'https://placehold.co/220x280/f3e5f5/4a148c?text=MY+PHAM'
        }
        img_url = img_map.get(menu_id, 'https://placehold.co/220x280/e8f0e9/326e51?text=PROMO')
        
        promo_html = f'''
                                <div class="mega-promo-img" style="margin-left: auto; padding-left: 20px;">
                                    <a href="san-pham-ban-chay.html"><img src="{img_url}" alt="Promo {menu_id}" style="border-radius: 6px; width: 220px; height: 100%; object-fit: cover;"></a>
                                </div>
                            </div>'''
        
        # Replace href="#" internally
        content = content.replace('href="#"', 'href="san-pham-ban-chay.html"')
        
        # Append promo_html by replacing the last </div>
        # Be careful, the match object ends with </div>
        # Let's string replace the last </div>
        content_without_last_div = content.rsplit('</div>', 1)[0]
        return content_without_last_div + promo_html

    # We match each submenu block exactly from <div class="mega-submenu" ...> down to its outer </div>
    # Note: re.DOTALL is needed but matching a nested div accurately with regex is notoriously hard.
    # Fortunately, our injected mega-submenu is perfectly strictly 2 levels deep, ending right before another <div class="mega-submenu" or the final </div> of mega-menu-panel.
    
    # Let's split by <div class="mega-submenu
    if '<div class="mega-submenu' in html:
        parts = html.split('<div class="mega-submenu')
        new_html = parts[0]
        
        for i in range(1, len(parts)):
            part = parts[i]
            # reconstructed tag
            part = '<div class="mega-submenu' + part
            
            # The part ends where?
            # It ends either at the end of the file (impossible), or before the next mega-submenu, BUT our split handled the boundary.
            # However, the LAST part contains the rest of the HTML page!
            # So for the LAST part, we only want to match up to its closing </div> (which aligns with `mega-canhan`)
            
            # Actually, the safest way is to do targeted replacements based on known content.
            # We know the last line of our injected submenu is `</div>` before the next `<div class="mega-...`
            
            # Let's just do targeted replaces for the 5 submenus specifically.
            pass
            
    # Better approach: 
    # Just replace href="#" in mega-menu-panel natively.
    if '<div class="mega-menu-panel">' in html:
        panel_split = html.split('<div class="mega-menu-panel">')
        if len(panel_split) > 1:
            panel_body, rest = panel_split[1].split('</div>\n                    </li>\n                    <li class="nav-separator">|</li>', 1)
            
            # Now we have the exact isolated panel_body. Let's do replacements inside it!
            panel_body = panel_body.replace('href="#"', 'href="san-pham-ban-chay.html"')
            
            # Insert Promo Img at the end of each "mega-col" container? 
            # No, mega-promo-img is a sibling of mega-col.
            # We can find `</div>\n                            <div class="mega-submenu` and insert there!
            promo1 = '''
                                <div class="mega-promo-img" style="margin-left: auto; padding-left: 20px;">
                                    <a href="san-pham-ban-chay.html"><img src="https://placehold.co/220x280/e8f0e9/326e51?text=UONG+THA+GA" style="border-radius:6px;width:100%;"></a>
                                </div>
                            </div>
                            <div class="mega-submenu'''
            panel_body = panel_body.replace('</div>\n                            <div class="mega-submenu" id="mega-banhkeo"', promo1 + '" id="mega-banhkeo"')
            
            promo2 = '''
                                <div class="mega-promo-img" style="margin-left: auto; padding-left: 20px;">
                                    <a href="san-pham-ban-chay.html"><img src="https://placehold.co/220x280/fff3e0/e65100?text=SNACK+SALE" style="border-radius:6px;width:100%;"></a>
                                </div>
                            </div>
                            <div class="mega-submenu'''
            panel_body = panel_body.replace('</div>\n                            <div class="mega-submenu" id="mega-giavi"', promo2 + '" id="mega-giavi"')

            promo3 = '''
                                <div class="mega-promo-img" style="margin-left: auto; padding-left: 20px;">
                                    <a href="san-pham-ban-chay.html"><img src="https://placehold.co/220x280/ffebee/b71c1c?text=GIA+VI+HOT" style="border-radius:6px;width:100%;"></a>
                                </div>
                            </div>
                            <div class="mega-submenu'''
            panel_body = panel_body.replace('</div>\n                            <div class="mega-submenu" id="mega-giadinh"', promo3 + '" id="mega-giadinh"')

            promo4 = '''
                                <div class="mega-promo-img" style="margin-left: auto; padding-left: 20px;">
                                    <a href="san-pham-ban-chay.html"><img src="https://placehold.co/220x280/e0f7fa/006064?text=NHA+CUA" style="border-radius:6px;width:100%;"></a>
                                </div>
                            </div>
                            <div class="mega-submenu'''
            panel_body = panel_body.replace('</div>\n                            <div class="mega-submenu" id="mega-canhan"', promo4 + '" id="mega-canhan"')

            # For the last one (mega-canhan), we just append it before its closing div
            promo5 = '''
                                <div class="mega-promo-img" style="margin-left: auto; padding-left: 20px;">
                                    <a href="san-pham-ban-chay.html"><img src="https://placehold.co/220x280/f3e5f5/4a148c?text=MY+PHAM" style="border-radius:6px;width:100%;"></a>
                                </div>
                            </div>'''
            # The last line of panel_body is currently: `</div>\n                            </div>\n                        </div>`
            panel_body = panel_body.rsplit('</div>', 2)
            panel_body = panel_body[0] + promo5[-34:] + "\n                        </div>" # wait this is messy
            
            # Let's do it safely
            if 'Đồ Dùng Khác' in panel_body:
                # the last submenu ends string
                # We can replace the literal ending of mega-canhan
                search_end = 'Bông / BVS / Phụ Kiện</a>\n                                </div>\n                            </div>\n                        </div>'
                replace_end = 'Bông / BVS / Phụ Kiện</a>\n                                </div>\n' + promo5 + '\n                        </div>'
                panel_body = panel_body.replace(search_end, replace_end)
            
            html = panel_split[0] + '<div class="mega-menu-panel">' + panel_body + '</div>\n                    </li>\n                    <li class="nav-separator">|</li>' + rest
            
            with codecs.open(filename, 'w', 'utf-8') as f:
                f.write(html)
            print(f"Injected promos in {filename}")
