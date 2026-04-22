import codecs
import re

filepath = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Remove the duplicate new-style initCharts block (lines 1310-1353 range: from var _chartsInited to closing })
# and the duplicate setInterval block right after it
# Pattern: the standalone injected block that starts with var _chartsInited and includes 2 duplicate setInterval blocks

# Remove the first injected initCharts block (the one added as a fix that caused duplication)
new_block_pattern = r'\n// ===== CHARTS =====\r?\n        var _chartsInited.*?}\n\n// ===== CLOCK =====\r?\n        setInterval.*?}, 1000\);\r?\n\r?\n        // ===== CHARTS =====\r?\n        function initCharts\(\)'

# Instead, let's do a targeted string removal using exact line content
# Lines 1310-1368 (the duplicate block):
# Remove the standalone new block that starts with "var _chartsInited"
old_dup = (
    "\nvar _chartsInited = false;\n"
    "function initCharts() {\n"
    "    if(_chartsInited) return;\n"
)

if "var _chartsInited = false;" in content:
    # Find the start and end of the duplicate block
    start_marker = "\nvar _chartsInited = false;"
    end_marker = "}\n\n// ===== CLOCK =====\r\n        setInterval(() => {"
    
    idx_start = content.find(start_marker)
    # Find the corresponding duplicate setInterval block
    dup_setinterval = "\n// ===== CLOCK =====\r\n        setInterval(() => {\r\n            const now = new Date();\r\n            document.getElementById('currentTime').textContent = now.toLocaleTimeString('vi-VN');\r\n        }, 1000);\r\n\r\n        // ===== CHARTS =====\r\n        function initCharts()"
    
    idx_dup_si = content.find(dup_setinterval)
    
    if idx_start != -1:
        # Find end of the standalone initCharts block - look for end of function
        # It ends right before "// ===== CLOCK =====" repeated line
        idx_end_of_charts_block = content.find("\n\n// ===== CLOCK =====\r\n        setInterval", idx_start)
        if idx_end_of_charts_block != -1:
            # Remove from start_marker to idx_end_of_charts_block
            chunk_to_remove = content[idx_start:idx_end_of_charts_block]
            content = content.replace(chunk_to_remove, "", 1)
            print(f"Removed duplicate initCharts block ({len(chunk_to_remove)} chars)")
        else:
            print("Could not find end of duplicate block via clock marker")
    else:
        print("Duplicate block not found")
else:
    print("No duplicate found - file may already be clean")

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)

# Verify
with codecs.open(filepath, 'r', 'utf-8') as f:
    check = f.read()
count = check.count("function initCharts")
print(f"initCharts count after fix: {count}")
count_si = check.count("setInterval")
print(f"setInterval count after fix: {count_si}")
