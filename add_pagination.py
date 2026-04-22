import codecs
import re

html_pagination = """
                    <!-- Pagination matched to screenshot -->
                    <div style="display:flex; justify-content:center; align-items:center; gap:16px; margin-top:32px; font-size:18px; font-weight:600; font-family: 'Inter', sans-serif;">
                        <span style="cursor:pointer; color:#000;"><i class="fas fa-chevron-left" style="font-size:16px;"></i></span>
                        <span style="background:#4a7251; color:#fff; width:44px; height:44px; display:flex; align-items:center; justify-content:center; border-radius:12px; cursor:default;">1</span>
                        <span style="cursor:pointer; color:#000;">2</span>
                        <span style="cursor:pointer; color:#000;">3</span>
                        <span style="cursor:pointer; color:#000;">4</span>
                        <span style="cursor:pointer; color:#000;">5</span>
                        <span style="cursor:pointer; color:#000;"><i class="fas fa-chevron-right" style="font-size:16px;"></i></span>
                    </div>
"""

try:
    with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8-sig') as f:
        html = f.read()

    # Need to insert this pagination block exactly after <div class="products-grid" ...> ... </div>
    # The layout structure is:
    # <div class="products-grid" ...>
    #     <!-- cards -->
    # </div>
    # <div class="cat-main"> is the parent
    
    # We will search for the end of products-grid.
    # It might be followed by </div> then </div>. 
    # Let's replace the end: html.replace('</div>\n                </div>\n            </div>\n        </div>\n    </main>', html_pagination + '\n                </div>\n            </div>\n        </div>\n    </main>')
    
    target = '                    </div>\n                </div>\n            </div>\n        </div>\n    </main>'
    
    if target in html:
        new_html = html.replace(target, '                    </div>\n' + html_pagination + '                </div>\n            </div>\n        </div>\n    </main>')
        with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
            f.write(new_html)
        print("Updated pagination successfully")
    else:
        # Fallback regex
        match = re.search(r'(<div class="products-grid"[^>]*>.*?(?:\n\s*</div>))(\s*</div>\s*</div>\s*</div>)', html, re.DOTALL)
        if match:
            new_html = html[:match.start(2)] + "\n" + html_pagination + html[match.start(2):]
            with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
                f.write(new_html)
            print("Updated pagination via regex fallback")
        else:
            print("Failed to find injection point")
            
except Exception as e:
    print(f"Error: {e}")
