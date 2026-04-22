import codecs

with codecs.open('admin.html', 'r', 'utf-8-sig') as f:
    lines = f.readlines()

# Find the broken script src line (line 9 = index 8)
# It looks like: <script src="https://cdn.jsdelivr.net/npm/chart.js">
new_lines = []
i = 0
fixed = False
while i < len(lines):
    line = lines[i]
    # Detect the broken pattern: script tag with src AND opening brace (not self-closing, not />)
    if 'cdn.jsdelivr.net/npm/chart.js' in line and not fixed:
        # Consume lines until we find </script>
        chunk = line
        j = i + 1
        while j < len(lines) and '</script>' not in lines[j]:
            chunk += lines[j]
            j += 1
        if j < len(lines):
            j += 1  # skip the </script> line too
        
        # Replace the whole broken chunk with two correct script tags
        replacement = '''    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script>
        // Login handler
        window.doLogin = function(){
            var u = document.getElementById('loginUser').value.trim();
            var passEl = document.getElementById('loginPassField') || document.getElementById('loginPass');
            var p = passEl ? passEl.value.trim() : '';
            if(u === 'admin' && p === 'admin123'){
                document.getElementById('loginOverlay').style.display='none';
                document.getElementById('adminApp').style.display='flex';
                setTimeout(function(){ try{ initCharts(); }catch(e){console.error(e);} }, 200);
                try{ renderData(); } catch(e){console.error(e);}
            } else {
                var err = document.getElementById('loginError');
                if(err) err.style.display='block';
            }
        };
        window.doLogout = function(){
            document.getElementById('adminApp').style.display='none';
            document.getElementById('loginOverlay').style.display='flex';
            var pf = document.getElementById('loginPassField') || document.getElementById('loginPass');
            if(pf) pf.value='';
        };
    </script>
'''
        new_lines.append(replacement)
        i = j
        fixed = True
        print(f"Fixed broken chart.js script tag at line {i}, consumed {j-i+1} lines")
    else:
        new_lines.append(line)
        i += 1

if fixed:
    with codecs.open('admin.html', 'w', 'utf-8') as f:
        f.writelines(new_lines)
    print("admin.html saved successfully!")
else:
    print("ERROR: Could not find the broken script tag!")
    # Show what lines 8-24 look like
    for idx, l in enumerate(lines[7:24], start=8):
        print(f"Line {idx}: {repr(l[:80])}")
