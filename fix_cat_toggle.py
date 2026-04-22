import codecs, re

paths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\hang-moi-ve.html'
]

# 1. Fix cat-toggle: replace filterByCategory click with toggleCatMenu
OLD_PATTERNS = [
    (r'<a class="cat-toggle" href="javascript:void\(0\)" onclick="filterByCategory\(this,\'Chăm Sóc Tóc\'\)">',
     '<a class="cat-toggle" href="javascript:void(0)" onclick="toggleCatMenu(this)">'),
    (r'<a class="cat-toggle" href="javascript:void\(0\)" onclick="filterByCategory\(this,\'Chăm Sóc Da Mặt\'\)">',
     '<a class="cat-toggle" href="javascript:void(0)" onclick="toggleCatMenu(this)">'),
    (r'<a class="cat-toggle" href="javascript:void\(0\)" onclick="filterByCategory\(this,\'Chăm Sóc Cơ Thể\'\)">',
     '<a class="cat-toggle" href="javascript:void(0)" onclick="toggleCatMenu(this)">'),
    (r'<a class="cat-toggle" href="javascript:void\(0\)" onclick="filterByCategory\(this,\'Vệ Sinh Nhà Cửa\'\)">',
     '<a class="cat-toggle" href="javascript:void(0)" onclick="toggleCatMenu(this)">'),
]

TOGGLE_JS = """
<script id="cat-toggle-js">
function toggleCatMenu(btn) {
    var sub = btn.nextElementSibling;
    if (!sub) return;
    var open = sub.style.display !== 'none' && sub.style.display !== '';
    sub.style.display = open ? 'none' : 'block';
    var arrow = btn.querySelector('.cat-arrow');
    if (arrow) arrow.style.transform = open ? '' : 'rotate(90deg)';
}
</script>
"""

for path in paths:
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()
    
    for old, new in OLD_PATTERNS:
        html = re.sub(old, new, html)
    
    # Remove old toggle JS if already there
    html = re.sub(r'<script id="cat-toggle-js">.*?</script>', '', html, flags=re.DOTALL)
    
    # Inject new toggle JS before </body>
    html = html.replace('</body>', TOGGLE_JS + '\n</body>')
    
    # CRITICAL: Ensure all cat-children start hidden
    html = re.sub(
        r'<ul class="cat-children" style="[^"]*">',
        '<ul class="cat-children" style="display:none;padding-left:14px;list-style:none;margin-top:4px;">',
        html
    )
    
    with codecs.open(path, 'w', 'utf-8') as f:
        f.write(html)
    print(f"Fixed: {path}")
