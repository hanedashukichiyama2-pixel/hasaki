import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

MENU_OLD = """<div class="menu-item" onclick="switchPage('kol',this)">
                    <i class="fas fa-star"></i> KOL / KOC
                </div>"""

MENU_NEW = """<div class="menu-item" onclick="switchPage('kol',this)">
                    <i class="fas fa-star"></i> KOL / KOC
                </div>
                <div class="menu-item" onclick="switchPage('kol-campaign',this)">
                    <i class="fas fa-bullhorn"></i> Chiến dịch KOL
                </div>
                <div class="menu-item" onclick="switchPage('kol-analytics',this)">
                    <i class="fas fa-chart-line"></i> Hiệu quả KOL
                </div>"""

# Ensure we don't inject multiple times
if "switchPage('kol-campaign',this)" not in text:
    if MENU_OLD in text:
        text = text.replace(MENU_OLD, MENU_NEW)
    else:
        # Fallback regex just in case spacing is weird
        rx = re.compile(r'<div class="menu-item"[^>]*onclick="switchPage\(\'kol\'[^>]*>.*?KOL / KOC.*?</div>', re.DOTALL)
        match = rx.search(text)
        if match:
            text = text[:match.end()] + "\n                <div class=\"menu-item\" onclick=\"switchPage('kol-campaign',this)\">\n                    <i class=\"fas fa-bullhorn\"></i> Chiến dịch KOL\n                </div>\n                <div class=\"menu-item\" onclick=\"switchPage('kol-analytics',this)\">\n                    <i class=\"fas fa-chart-line\"></i> Hiệu quả KOL\n                </div>" + text[match.end():]

# Clean up any broken old A tags I might have injected randomly if any exist
text = text.replace("""<a href="#" class="nav-item" onclick="switchPage('page-kol-campaign', this)"><i class="fas fa-bullhorn"></i> Chiến dịch KOL</a>""", "")
text = text.replace("""<a href="#" class="nav-item" onclick="switchPage('page-kol-analytics', this)"><i class="fas fa-chart-line"></i> Phân tích KOL</a>""", "")
text = text.replace("""<a href="#" class="nav-item" onclick="switchPage('page-kol-analytics', this)"><i class="fas fa-chart-line"></i> Hiệu quả KOL</a>""", "")

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Sidebar Navigation Patched")
