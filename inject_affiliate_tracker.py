import codecs

fp = r'c:\xampp\htdocs\hasaki\assets\js\main.js'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

TRACKING_MODULE = """
// --- AFFILIATE TRACKING MODULE ---
// Handles URL parsing, persistence, and overriding of KOL affiliate links
document.addEventListener('DOMContentLoaded', function() {
    // 1. Check URL for affiliate parameter
    const urlParams = new URLSearchParams(window.location.search);
    const affId = urlParams.get('aff');
    
    // If a new aff is detected, override the old one in localStorage
    if (affId) {
        localStorage.setItem('hasaki_affiliate', affId);
        console.log("KOL Affiliate Code Saved: " + affId);
    }
    
    // 2. Intercept purchase actions to demonstrate persistent tracking
    document.addEventListener('click', function(e) {
        // Find if they clicked an "add to cart" or "buy" button
        var btn = e.target.closest('.btn-add-cart, .btn-buy, button, .product-card');
        // Very broad catch for demonstration purposes
        if (btn) {
            var isBuyAction = 
                (btn.innerText && (btn.innerText.includes('Mua') || btn.innerText.includes('Thêm'))) ||
                (btn.innerHTML && btn.innerHTML.includes('fa-shopping-cart')) ||
                btn.classList.contains('btn-add-cart');
                
            if (isBuyAction) {
                var currentAff = localStorage.getItem('hasaki_affiliate');
                if (currentAff) {
                    // Prevent duplicates
                    if (document.getElementById('affTrackingToast')) return;
                    
                    var toast = document.createElement('div');
                    toast.id = 'affTrackingToast';
                    toast.innerHTML = 'Hệ thống Affiliate: Đơn hàng này sẽ được tính hoa hồng cho KOL/KOC: <strong style="color:#f1c40f;">' + currentAff + '</strong>';
                    toast.style.cssText = 'position:fixed;bottom:20px;left:20px;background:#1a3a2a;color:white;padding:14px 20px;border-radius:8px;box-shadow:0 4px 15px rgba(0,0,0,0.3);z-index:99999;font-size:14px;border-left:4px solid #f58220;';
                    document.body.appendChild(toast);
                    setTimeout(function() {
                        if (toast.parentNode) toast.parentNode.removeChild(toast);
                    }, 4000);
                }
            }
        }
    });
});
"""

if '// --- AFFILIATE TRACKING MODULE ---' not in text:
    text += '\n' + TRACKING_MODULE
    with codecs.open(fp, 'w', 'utf-8') as f:
        f.write(text)
    print("SUCCESS: Affiliate tracking module appended")
else:
    print("ALREADY APPLIED")
