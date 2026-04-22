import codecs

js_path = r'c:\xampp\htdocs\hasaki\assets\js\main.js'
with codecs.open(js_path, 'r', 'utf-8') as f:
    js_content = f.read()

# Replace setHMVSort
old_fn = r"""window.setHMVSort = function(btn, type) {
    let parent = btn.parentElement;
    let buttons = parent.querySelectorAll('button');
    buttons.forEach(b => {
        b.style.color = '#555';
        b.style.fontWeight = 'normal';
        b.style.borderBottom = 'none';
        b.classList.remove('active');
    });
    
    btn.style.color = '#e74c3c';
    btn.style.fontWeight = '600';
    btn.style.borderBottom = '2px solid #e74c3c';
    btn.classList.add('active');"""

new_fn = r"""window.setHMVSort = function(btn, type) {
    // Globally reset all sort buttons on the page to prevent cumulative logic
    let allButtons = document.querySelectorAll('button[onclick^="setHMVSort"], button[onclick^="bcSort"]');
    allButtons.forEach(b => {
        b.style.color = '#555';
        b.style.fontWeight = 'normal';
        b.style.borderBottom = 'none';
        b.classList.remove('active');
    });
    
    btn.style.color = '#e74c3c';
    btn.style.fontWeight = '600';
    btn.style.borderBottom = '2px solid #e74c3c';
    btn.classList.add('active');
    
    let parent = btn.parentElement;"""

if old_fn in js_content:
    js_content = js_content.replace(old_fn, new_fn)
    with codecs.open(js_path, 'w', 'utf-8') as f:
        f.write(js_content)
    print("Updated window.setHMVSort in main.js to globally reset filter states")
else:
    print("Could not find the exact pattern in main.js")

# In case there are bcSort functions inline or elsewhere, we should ensure they also reset globally.
