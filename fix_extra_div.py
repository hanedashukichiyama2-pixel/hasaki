import glob
import codecs
import re

for filepath in glob.glob('C:\\xampp\\htdocs\\hasaki\\*.html'):
    if filepath.endswith('submenus_extra.html'):
        continue

    with codecs.open(filepath, 'r', 'utf-8') as f:
        html = f.read()
    
    # We are looking for the exact block where the extra </div> was injected.
    # menu_panel_html ended with:
    #                               </div>
    #                           </div>
    #
    # We injected \n then \g<3> which is:
    # </div>
    #                     </li>
    
    # Let's target the exact sequence of the ending of mega-menu-panel + the bad div.
    pat = r'(<div class="mega-submenu"[^>]*>.*?</div\s*>\s*</div\s*>)\s*</div\s*>\n(\s*</li\s*>)'
    
    if re.search(pat, html, re.DOTALL):
        new_html = re.sub(pat, r'\1\n\2', html, flags=re.DOTALL)
        if new_html != html:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(new_html)
            print(f"Fixed extra div in {filepath}")
    else:
        # Fallback literal targeting
        pat2 = r'(\s*</div\s*>\s*)</div\s*>(\s*</li\s*>\s*<li class="nav-separator">)'
        if re.search(pat2, html):
            new_html = re.sub(pat2, r'\1\2', html)
            if new_html != html:
                with codecs.open(filepath, 'w', 'utf-8') as f:
                    f.write(new_html)
                print(f"Fixed extra div in {filepath} using fallback")
