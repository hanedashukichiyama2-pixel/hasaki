import codecs
import re

js_path = r'c:\xampp\htdocs\hasaki\assets\js\main.js'
with codecs.open(js_path, 'r', 'utf-8') as f:
    js_content = f.read()

# Make sure we don't duplicate
if 'GLOBAL FILTER MANAGER' in js_content:
    print("Already injected global manager")
else:
    # Inject it at the end
    global_manager = """
// --- GLOBAL FILTER MANAGER ---
document.addEventListener('DOMContentLoaded', function() {
    const checkboxes = document.querySelectorAll('aside input[type="checkbox"]');

    // Make checkboxes mutually exclusive among themselves AND clear top sort
    checkboxes.forEach(cb => {
        cb.addEventListener('change', function() {
            if (this.checked) {
                // Clear all other checkboxes
                checkboxes.forEach(other => {
                    if (other !== this) other.checked = false;
                });
                
                // Clear top sort buttons
                if (window.resetAllSortButtonsGlobally) {
                    window.resetAllSortButtonsGlobally();
                }
            }
            
            // If inline filterProducts exists, call it (some pages define this inline)
            if (typeof window.filterProducts === 'function') {
                window.filterProducts();
            }
        });
    });
});

window.clearAllCheckboxes = function() {
    const checkboxes = document.querySelectorAll('aside input[type="checkbox"]');
    checkboxes.forEach(cb => { cb.checked = false; });
    if (typeof window.filterProducts === 'function') {
        window.filterProducts();
    } else {
        const products = document.querySelectorAll('div[style*="grid-template-columns"] > a');
        products.forEach(p => p.style.display = '');
    }
};

window.resetAllSortButtonsGlobally = function() {
    let allButtons = document.querySelectorAll('button[onclick^="setHMVSort"], button[onclick^="bcSort"], .sort-btn');
    allButtons.forEach(b => {
        b.style.color = '#555';
        b.style.fontWeight = 'normal';
        b.style.borderBottom = 'none';
        b.classList.remove('active');
        
        // Custom reset for bcSort buttons that originally had fontWeight:400 and f58220
        if (b.getAttribute('onclick') && b.getAttribute('onclick').includes('bcSort')) {
            b.style.fontWeight = '400';
            b.style.borderBottom = 'none';
        }
    });
};

window.bcSort = function(btn) {
    if (window.clearAllCheckboxes) window.clearAllCheckboxes();
    window.resetAllSortButtonsGlobally();
    btn.style.color = '#f58220';
    btn.style.fontWeight = '700';
    btn.style.borderBottom = '2px solid #f58220';
    // Additional styling might be needed
};
"""
    
    # We ALSO need to modify existing `window.setHMVSort` to call these resets cleanly instead
    # The current setHMVSort looks like this:
    old_sethmv_start = r"""window.setHMVSort = function(btn, type) {
    // Globally reset all sort buttons on the page to prevent cumulative logic
    let allButtons = document.querySelectorAll('button[onclick^="setHMVSort"], button[onclick^="bcSort"]');
    allButtons.forEach(b => {
        b.style.color = '#555';
        b.style.fontWeight = 'normal';
        b.style.borderBottom = 'none';
        b.classList.remove('active');
    });"""

    new_sethmv_start = r"""window.setHMVSort = function(btn, type) {
    if (window.clearAllCheckboxes) window.clearAllCheckboxes();
    if (window.resetAllSortButtonsGlobally) window.resetAllSortButtonsGlobally();"""

    js_content = js_content.replace(old_sethmv_start, new_sethmv_start)
    js_content += "\n" + global_manager
    
    with codecs.open(js_path, 'w', 'utf-8') as f:
        f.write(js_content)
    
    print("Injected Global Filter Manager and globally exposed bcSort")
