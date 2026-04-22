import codecs, re

with codecs.open('admin.html', 'r', 'utf-8-sig') as f:
    html = f.read()

# The issue: Chart.js cdn script is in <head>, but the canvas elements
# and initCharts() are called inside the login flow. 
# The IIFE patch calls initCharts() which may run before Chart is loaded.
# Fix: wrap initCharts inside a check + move Chart.js script to end of body.

# 1. Move Chart.js script from <head> to just before </body>
chartjs_tag = '<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>'
if chartjs_tag in html:
    html = html.replace(chartjs_tag, '')  # remove from head
    # Add Chart.js at end of body, before our IIFE
    html = html.replace('</body>', chartjs_tag + '\n</body>')
    print("Moved Chart.js to end of body")
else:
    print("Chart.js tag not found in expected format, checking...")
    idx = html.find('chart.js')
    print(f"chart.js found at index {idx}")
    print(repr(html[max(0,idx-50):idx+100]))

# 2. Fix the initCharts call inside our IIFE to wait for Chart.js availability
old_try = "      try{ initCharts(); } catch(e){}"
new_try = """      // Wait for Chart.js to be available before initing
      function waitForChartJs(fn, maxWait){
        if(typeof Chart !== 'undefined'){ fn(); }
        else if(maxWait > 0){ setTimeout(function(){ waitForChartJs(fn, maxWait-100); }, 100); }
      }
      waitForChartJs(initCharts, 5000);"""

if old_try in html:
    html = html.replace(old_try, new_try)
    print("Fixed initCharts timing")
else:
    print("Could not find initCharts try block to patch - trying simpler approach")
    # Simpler: just defer the entire initCharts call
    html = html.replace(
        'try{ initCharts(); renderData(); } catch(e){}',
        'try{ renderData(); } catch(e){} setTimeout(function(){ try{ initCharts(); }catch(e){ console.error("Chart init failed:", e); }}, 500);'
    )
    print("Used setTimeout fallback for initCharts")

with codecs.open('admin.html', 'w', 'utf-8') as f:
    f.write(html)

print("Patch complete!")
