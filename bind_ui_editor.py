import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. Inject root variables and startup script
HEAD_INJECT = """
    <style id="dynamicVars">
        :root {
            --primary-color: #2d6a4f;
            --accent-color: #f58220;
            --bg-color: #f0f2f5;
            --sidebar-color: #1a3a2a;
        }
    </style>
    <script>
        (function(){
            try {
                var prefs = JSON.parse(localStorage.getItem('adminUiSettings'));
                if(prefs) {
                    var r = document.documentElement;
                    if(prefs.primary) r.style.setProperty('--primary-color', prefs.primary);
                    if(prefs.accent) r.style.setProperty('--accent-color', prefs.accent);
                    if(prefs.bg) r.style.setProperty('--bg-color', prefs.bg);
                }
            } catch(e){}
        })();
    </script>
"""

# Find where to inject (<head>)
if '<style id="dynamicVars">' not in text:
    text = text.replace('</head>', HEAD_INJECT + '\n</head>')

# 2. Extract CSS block and replace hardcoded colors
start_style = text.find('<style>')
end_style = text.find('</style>', start_style)

if start_style != -1 and end_style != -1:
    css_content = text[start_style:end_style]
    
    # Replace colors in CSS ONLY (so we don't break Chart.js inline strings)
    # primary: #2d6a4f
    # accent: #f58220
    # background: #f0f2f5 and #f1f2f6
    # sidebar: #1a3a2a
    
    css_content = re.sub(r'(?i)#2d6a4f', 'var(--primary-color)', css_content)
    css_content = re.sub(r'(?i)#f58220', 'var(--accent-color)', css_content)
    css_content = re.sub(r'(?i)#f0f2f5', 'var(--bg-color)', css_content)
    css_content = re.sub(r'(?i)#f1f2f6', 'var(--bg-color)', css_content)
    css_content = re.sub(r'(?i)#1a3a2a', 'var(--sidebar-color)', css_content)
    
    text = text[:start_style] + css_content + text[end_style:]

# 3. Add JS to bind the UI Editor components
# The UI editor has ID colorPrimary, colorAccent, colorBg
# We need to bind them in DOMContentLoaded

UI_JS = """
        // ===== UI EDITOR ======
        document.addEventListener('DOMContentLoaded', function() {
            var cp = document.getElementById('colorPrimary');
            var ca = document.getElementById('colorAccent');
            var cb = document.getElementById('colorBg');
            
            var prefs = JSON.parse(localStorage.getItem('adminUiSettings')) || {};
            
            if(cp && prefs.primary) cp.value = prefs.primary;
            if(ca && prefs.accent) ca.value = prefs.accent;
            if(cb && prefs.bg) cb.value = prefs.bg;
            
            function liveUpdate() {
                var r = document.documentElement;
                if(cp) r.style.setProperty('--primary-color', cp.value);
                if(ca) r.style.setProperty('--accent-color', ca.value);
                if(cb) r.style.setProperty('--bg-color', cb.value);
            }
            
            if(cp) cp.addEventListener('input', liveUpdate);
            if(ca) ca.addEventListener('input', liveUpdate);
            if(cb) cb.addEventListener('input', liveUpdate);
            
            // Override the save button
            window.saveUiSettings = function() {
                var newPrefs = {
                    primary: cp ? cp.value : '#2d6a4f',
                    accent: ca ? ca.value : '#f58220',
                    bg: cb ? cb.value : '#f0f2f5'
                };
                localStorage.setItem('adminUiSettings', JSON.stringify(newPrefs));
                showToast('✅ Đã lưu cài đặt giao diện thành công!');
            };
        });
"""

# Replace the old COLOR PICKERS block inside completely
old_picker_block = """        // ===== COLOR PICKERS =====
        document.addEventListener('DOMContentLoaded', function () {
            ['colorPrimary', 'colorAccent', 'colorBg'].forEach(function(id) {
                var el = document.getElementById(id);
                if (el) el.addEventListener('input', function () {
                    var valEl = document.getElementById(id + 'Val');
                    if (valEl) valEl.textContent = this.value;
                });
            });
        });"""

if old_picker_block in text:
    text = text.replace(old_picker_block, UI_JS)
else:
    # Just append before </script> in case it's slightly modified
    if 'window.saveUiSettings' not in text:
        text = text.replace('    </script>\r\n</body>', UI_JS + '\r\n    </script>\r\n</body>')
        text = text.replace('    </script>\n</body>', UI_JS + '\n    </script>\n</body>')

# 4. Modify the Save button in HTML
# Find the button matching "Lưu & áp dụng"
text = re.sub(
    r'<button\s+class="btn-success"[^>]*>Lưu\s+&\s+áp\s+dụng</button>',
    r'<button class="btn-success" onclick="saveUiSettings()">Lưu & áp dụng</button>',
    text
)
# Match if it has btn-success and btn-sm
text = re.sub(
    r'<button\s+class="btn-sm\s+btn-success"[^>]*>Lưu\s+&\s+áp\s+dụng</button>',
    r'<button class="btn-sm btn-success" onclick="saveUiSettings()">Lưu & áp dụng</button>',
    text
)

# And also ensure the values inside inputs also update their labels
UI_JS = UI_JS.replace('liveUpdate() {', "liveUpdate() {\n                if(cp) document.getElementById('colorPrimaryVal').textContent = cp.value;\n                if(ca) document.getElementById('colorAccentVal').textContent = ca.value;\n                if(cb) document.getElementById('colorBgVal').textContent = cb.value;")

# re-run replace if we appended instead
if 'window.saveUiSettings' not in text:
    pass # we handled it above

# Run the update
old_picker_block_regex = r'// ===== COLOR PICKERS =====\s*document\.addEventListener\(\'DOMContentLoaded\', function \(\) \{\s*\[\'colorPrimary\', \'colorAccent\', \'colorBg\'\]\.forEach\(function\(id\) \{\s*var el = document\.getElementById\(id\);\s*if \(el\) el\.addEventListener\(\'input\', function \(\) \{\s*var valEl = document\.getElementById\(id \+ \'Val\'\);\s*if \(valEl\) valEl\.textContent = this\.value;\s*\}\);\s*\}\);\s*\}\);'

text = re.sub(old_picker_block_regex, UI_JS, text)

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: UI editor bindings injected securely.")
