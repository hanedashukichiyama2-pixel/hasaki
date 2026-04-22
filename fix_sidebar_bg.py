import glob
import codecs
import re

for filepath in glob.glob(r'c:\xampp\htdocs\hasaki\*.html'):
    with codecs.open(filepath, 'r', 'utf-8') as f:
        html = f.read()

    # The tag looks like:
    # <div class="mega-sidebar-item section-label" style="font-weight: bold; background: #326e51; color: white;">Hệ Thống Bách Hóa</div>
    # Or variations. We just want to replace the style.
    
    pat = r'<div class="mega-sidebar-item section-label"[^>]*>([\s\S]*?)</div>'
    
    def replacer(m):
        inner_text = m.group(1)
        return '<div class="mega-sidebar-item section-label" style="font-weight: bold; color: #333; padding-bottom: 5px; border-bottom: 2px solid #eee; margin-bottom: 8px; font-size: 14px;">' + inner_text + '</div>'

    new_html = re.sub(pat, replacer, html)

    if new_html != html:
        with codecs.open(filepath, 'w', 'utf-8') as f:
            f.write(new_html)
        print(f'Fixed mega menu bg in {filepath}')
print('Done!')
