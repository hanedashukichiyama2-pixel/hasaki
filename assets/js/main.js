// Main JavaScript for Hasaki clone
document.addEventListener('DOMContentLoaded', function () {
    console.log('DOM Fully Loaded and Parsed');
    // Initialization code for sliders, tabs could be added here

    // Initialize Hero Swiper
    var heroSwiper = new Swiper(".heroSwiper", {
        loop: true,
        autoplay: {
            delay: 3000,
            disableOnInteraction: false,
        },
        effect: "fade",
        fadeEffect: {
            crossFade: true
        },
        navigation: {
            nextEl: ".swiper-button-next",
            prevEl: ".swiper-button-prev",
        }
    });
});

window.showMegaSubmenu = function (id) {
    // Hide all submenus
    var submenus = document.querySelectorAll('.mega-submenu');
    submenus.forEach(function (el) {
        el.classList.remove('active');
        el.style.display = 'none';
    });

    // Deactivate all sidebar items
    var sidebarItems = document.querySelectorAll('.mega-sidebar-item');
    sidebarItems.forEach(function (el) {
        el.style.color = '#333';
        el.style.borderLeft = 'none';
        el.style.fontWeight = 'normal';
    });

    // Show target submenu
    var target = document.getElementById('mega-' + id);
    if (target) {
        target.classList.add('active');
        target.style.display = 'flex';
    }

    // Highlight the event target (the hovered sidebar item) -> event.currentTarget
    if (event && event.currentTarget) {
        event.currentTarget.style.color = '#e53935';
        event.currentTarget.style.borderLeft = '3px solid #e53935';
        event.currentTarget.style.fontWeight = 'bold';
    }
};

window.setHMVSort = function (btn, type) {
    if (window.clearAllCheckboxes) window.clearAllCheckboxes();
    if (window.resetAllSortButtonsGlobally) window.resetAllSortButtonsGlobally();

    btn.style.color = '#e74c3c';
    btn.style.fontWeight = '600';
    btn.style.borderBottom = '2px solid #e74c3c';
    btn.classList.add('active');

    let parent = btn.parentElement;

    let grid = parent.nextElementSibling;
    let cards = Array.from(grid.children);

    cards.sort((a, b) => {
        let priceElemA = a.querySelector('div[style*="color:#e74c3c"]');
        let priceElemB = b.querySelector('div[style*="color:#e74c3c"]');

        let priceA = 0; let priceB = 0;
        if (priceElemA) {
            let txtA = priceElemA.innerText.split(' ')[0].replace(/\./g, '').trim();
            priceA = parseInt(txtA) || 0;
        }
        if (priceElemB) {
            let txtB = priceElemB.innerText.split(' ')[0].replace(/\./g, '').trim();
            priceB = parseInt(txtB) || 0;
        }

        if (type === 'thap') return priceA - priceB;
        if (type === 'cao') return priceB - priceA;

        // For moi/ban, simple id sorting or Math.random can suffice for UI realism initially
        let idA = parseInt(a.getAttribute('data-id')) || Math.random();
        let idB = parseInt(b.getAttribute('data-id')) || Math.random();
        return idA - idB;
    });

    grid.innerHTML = '';
    cards.forEach(c => grid.appendChild(c));
};

// Login Modal Functions
window.openLoginModal = function () {
    if (window.closeRegisterModal) closeRegisterModal();
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.style.display = 'flex';
    }

    // Close dropdown if open (since hover is CSS-based, clicking button triggers this)
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) {
        dropdown.style.display = 'none';
        setTimeout(() => dropdown.style.display = '', 100); // restore hover behavior
    }
};

window.closeLoginModal = function () {
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.style.display = 'none';
    }
};

// Close modal when clicking outside the content
document.addEventListener('DOMContentLoaded', function () {
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.addEventListener('click', function (e) {
            if (e.target === modal) {
                closeLoginModal();
            }
        });
    }
});

// Click mechanism for the dropdown
window.toggleAuthDropdown = function (event) {
    if (event) {
        event.preventDefault();
        event.stopPropagation();
    }
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) {
        dropdown.classList.toggle('show');
    }
};

document.addEventListener('click', function (e) {
    var trigger = document.querySelector('.has-dropdown');
    var dropdown = document.querySelector('.auth-dropdown');
    // If the click is outside both trigger and dropdown itself, close the dropdown
    if (trigger && dropdown && !trigger.contains(e.target)) {
        dropdown.classList.remove('show');
    }
});

// Registration Modal Functions
window.openRegisterModal = function () {
    // Close login if open
    if (window.closeLoginModal) closeLoginModal();
    // Close dropdown 
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) dropdown.classList.remove('show');

    var modal = document.getElementById('registerModal');
    if (modal) {
        modal.style.display = 'flex';
        // Generate new captcha on open
        if (window.generateNewCaptcha) generateNewCaptcha();
    }
};

window.closeRegisterModal = function () {
    var modal = document.getElementById('registerModal');
    if (modal) {
        modal.style.display = 'none';
    }
};

document.addEventListener('DOMContentLoaded', function () {
    var rmodal = document.getElementById('registerModal');
    if (rmodal) {
        rmodal.addEventListener('click', function (e) {
            if (e.target === rmodal) {
                closeRegisterModal();
            }
        });
    }
});

window.generateNewCaptcha = function () {
    var chars = '0123456789abcdefghijklmnopqrstuvwxyz';
    var result = '';
    for (var i = 0; i < 4; i++) {
        result += chars.charAt(Math.floor(Math.random() * chars.length)) + ' ';
    }
    result = result.trim();
    var captchaDivs = document.querySelectorAll('.captcha-display');
    captchaDivs.forEach(function (div) {
        div.innerText = result;
    });
};


// --- GLOBAL FILTER MANAGER ---
document.addEventListener('DOMContentLoaded', function () {
    const checkboxes = document.querySelectorAll('aside input[type="checkbox"]');

    // Make checkboxes mutually exclusive among themselves AND clear top sort
    checkboxes.forEach(cb => {
        cb.addEventListener('change', function () {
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

window.clearAllCheckboxes = function () {
    const checkboxes = document.querySelectorAll('aside input[type="checkbox"]');
    checkboxes.forEach(cb => { cb.checked = false; });
    if (typeof window.filterProducts === 'function') {
        window.filterProducts();
    } else {
        const products = document.querySelectorAll('div[style*="grid-template-columns"] > a');
        products.forEach(p => p.style.display = '');
    }
};

window.resetAllSortButtonsGlobally = function () {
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

window.bcSort = function (btn) {
    if (window.clearAllCheckboxes) window.clearAllCheckboxes();
    window.resetAllSortButtonsGlobally();
    btn.style.color = '#f58220';
    btn.style.fontWeight = '700';
    btn.style.borderBottom = '2px solid #f58220';
    // Additional styling might be needed
};

// --- SHOW MORE TOGGLE ---
document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.filter-show-more').forEach(btn => {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            // Find the nearest filter-group container
            const container = btn.closest('.filter-group');
            const hiddenItems = container ? container.querySelectorAll('.hidden-brand') : [];
            const expanded = btn.classList.toggle('expanded');
            hiddenItems.forEach(el => {
                el.style.setProperty('display', expanded ? 'flex' : 'none', 'important');
            });
            btn.innerHTML = expanded
                ? 'Thu gọn <i class="fas fa-angle-up"></i>'
                : 'Xem thêm <i class="fas fa-angle-down"></i>';
        });
    });
});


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
