import glob
import codecs
import re

files = glob.glob(r'C:\xampp\htdocs\hasaki\*.html')
for filename in files:
    with codecs.open(filename, 'r', 'utf-8') as f:
        html = f.read()

    # The issue is exactly:
    #                         </div>\n</div>\n                    </li>\n                    <li class="nav-separator">|</li>
    
    pat1 = r'</div>\s*</div>\s*</li>\s*<li class="nav-separator">\|</li>'
    if re.search(pat1, html):
        new_html = re.sub(pat1, r'</div>\n                    </li>\n                    <li class="nav-separator">|</li>', html)
        with codecs.open(filename, 'w', 'utf-8') as f:
            f.write(new_html)
        print(f"Fixed duplicate div in {filename}")
    else:
        # Also let's check pat2 fallback cases if there's no separator
        pat2 = r'</div>\s*</div>\s*</li>'
        if re.search(pat2, html):
            # be careful not to match valid nested divs at the end of lists, but in our case it's specifically mega-menu 
            # let's use a very specific context
            pat3 = r'(<div class="mega-submenu" id="mega-canhan">.*?</div>\s*)</div>\s*</div>\s*</li>'
            if re.search(pat3, html, re.DOTALL):
                new_html = re.sub(pat3, r'\1</div>\n                    </li>', html, flags=re.DOTALL)
                with codecs.open(filename, 'w', 'utf-8') as f:
                    f.write(new_html)
                print(f"Fixed duplicate div using fallback in {filename}")
