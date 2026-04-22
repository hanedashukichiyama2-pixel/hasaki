import codecs

js_path = r'c:\xampp\htdocs\hasaki\assets\js\main.js'
with codecs.open(js_path, 'r', 'utf-8') as f:
    js_content = f.read()

# Make a new global manager in main.js
global_logic = """
// --- GLOBAL FILTER MANAGER ---
document.addEventListener('DOMContentLoaded', function() {
    const checkboxes = document.querySelectorAll('aside input[type="checkbox"]');
    const sortButtons = document.querySelectorAll('button[onclick^="setHMVSort"], button[onclick^="bcSort"], .sort-btn');

    // Function to clear all sidebar checkboxes
    window.clearAllCheckboxes = function() {
        checkboxes.forEach(cb => { cb.checked = false; });
        // Trigger generic filter update if custom logic exists inline
        if (typeof window.filterProducts === 'function') {
            window.filterProducts();
        } else {
            // Restore all products if no inline function exists
            const products = document.querySelectorAll('div[style*="grid-template-columns"] > a');
            products.forEach(p => p.style.display = '');
        }
    };

    // Make checkboxes mutually exclusive among themselves AND clear top sort
    checkboxes.forEach(cb => {
        cb.addEventListener('change', function() {
            if (this.checked) {
                // Clear all other checkboxes
                checkboxes.forEach(other => {
                    if (other !== this) other.checked = false;
                });
                // Clear top sort buttons
                window.resetAllSortButtonsGlobally();
            }
            
            // If inline filterProducts exists, call it (some pages define this inline)
            if (typeof window.filterProducts === 'function') {
                window.filterProducts();
            }
        });
    });
});

window.resetAllSortButtonsGlobally = function() {
    let allButtons = document.querySelectorAll('button[onclick^="setHMVSort"], button[onclick^="bcSort"], .sort-btn');
    allButtons.forEach(b => {
        b.style.color = '#555';
        b.style.fontWeight = 'normal';
        b.style.borderBottom = 'none';
        b.classList.remove('active');
        // also reset orange color for ban-chay variants
        if (b.onclick && b.onclick.toString().includes('bcSort')) {
            b.style.fontWeight = '400';
        }
    });
};
"""

# Replace window.setHMVSort in main.js to integrate with this
old_fn = r"""window.setHMVSort = function(btn, type) {"""
new_fn = r"""window.setHMVSort = function(btn, type) {
    if (window.clearAllCheckboxes) window.clearAllCheckboxes();
    window.resetAllSortButtonsGlobally();"""

if 'window.resetAllSortButtonsGlobally' not in js_content:
    # Inject logic
    js_content = js_content.replace(old_fn, global_logic + "\n" + new_fn)
    
    # Also strip the inner loop from setHMVSort since resetAllSortButtonsGlobally does it
    inner_loop = r"""let allButtons = document.querySelectorAll('button[onclick^="setHMVSort"], button[onclick^="bcSort"]');
    allButtons.forEach(b => {
        b.style.color = '#555';
        b.style.fontWeight = 'normal';
        b.style.borderBottom = 'none';
        b.classList.remove('active');
    });"""
    js_content = js_content.replace(inner_loop, "")
    
    with codecs.open(js_path, 'w', 'utf-8') as f:
        f.write(js_content)
    
    print("Injected Global Filter Manager into main.js")
else:
    print("Global Filter Manager already exists")
    
