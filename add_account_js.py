import codecs

filepath = r'c:\xampp\htdocs\hasaki\tai-khoan.html'

js_block = r"""
<script>
// ==============================================================
// TAB SWITCHING
// ==============================================================
function switchAccountTab(tabId, el) {
    document.querySelectorAll('.account-tab').forEach(function(t) {
        t.classList.remove('active');
    });
    var target = document.getElementById('tab-' + tabId);
    if (target) target.classList.add('active');
    document.querySelectorAll('.account-nav-item').forEach(function(item) {
        item.classList.remove('active');
    });
    if (el) el.classList.add('active');
}

// ==============================================================
// ORDER FILTERS & ACTIONS
// ==============================================================
document.addEventListener('DOMContentLoaded', function() {

    // --- Filter tabs ---
    var filterTabs = document.querySelectorAll('.order-filter-tab');
    var orderCards = document.querySelectorAll('.order-card');

    function normalize(str) {
        return str.toLowerCase()
            .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
            .replace(/\u0111/g,'d').replace(/\?/g,'').trim();
    }

    var keywords = {
        'tat ca': null,
        'cho xac nhan': 'cho',
        'dang giao': 'dang giao',
        'da giao': 'da giao',
        'da huy': 'huy'
    };

    filterTabs.forEach(function(tab) {
        tab.addEventListener('click', function() {
            filterTabs.forEach(function(t) { t.classList.remove('active'); });
            this.classList.add('active');
            var key = normalize(this.textContent.trim());
            var kw = keywords[key];
            orderCards.forEach(function(card) {
                if (kw === null || kw === undefined) {
                    card.style.display = '';
                } else {
                    var statusEl = card.querySelector('.order-status');
                    var txt = statusEl ? normalize(statusEl.textContent) : '';
                    card.style.display = txt.includes(kw) ? '' : 'none';
                }
            });
        });
    });

    // --- Xem chi tiet ---
    document.querySelectorAll('.order-btn-secondary').forEach(function(btn) {
        btn.addEventListener('click', function() {
            var card = this.closest('.order-card');
            if (!card) return;
            var id = card.querySelector('.order-id') ? card.querySelector('.order-id').textContent.trim() : '';
            var total = card.querySelector('.order-total b') ? card.querySelector('.order-total b').textContent.trim() : '';
            var date = card.querySelector('.order-date') ? card.querySelector('.order-date').textContent.trim() : '';
            alert('Chi tiet don hang\nMa: ' + id + '\n' + date + '\nTong tien: ' + total);
        });
    });

    // --- Huy don ---
    document.querySelectorAll('.order-btn-cancel').forEach(function(btn) {
        btn.addEventListener('click', function() {
            var card = this.closest('.order-card');
            if (!card) return;
            var id = card.querySelector('.order-id') ? card.querySelector('.order-id').textContent.trim() : '';
            if (confirm('Huy don hang ' + id + '?')) {
                var statusEl = card.querySelector('.order-status');
                if (statusEl) { statusEl.textContent = 'Da huy'; statusEl.className = 'order-status cancelled'; }
                this.parentNode.removeChild(this);
            }
        });
    });

    // --- Mua lai ---
    document.querySelectorAll('.order-btn-primary').forEach(function(btn) {
        btn.addEventListener('click', function() {
            alert('San pham da them vao gio hang!');
        });
    });

    // --- Danh gia ---
    document.querySelectorAll('.order-btn-review').forEach(function(btn) {
        btn.addEventListener('click', function() {
            alert('Chuc nang danh gia se som ra mat!');
        });
    });

    // --- Style for filter tabs ---
    var style = document.createElement('style');
    style.textContent=[
        '.order-filter-tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px;}',
        '.order-filter-tab{cursor:pointer;padding:7px 16px;border:1px solid #ddd;border-radius:20px;background:#fff;font-size:13px;color:#555;transition:all .2s;}',
        '.order-filter-tab.active,.order-filter-tab:hover{background:#326e51;color:#fff;border-color:#326e51;font-weight:600;}',
        '.order-status.cancelled{background:#e0e0e0!important;color:#555!important;}'
    ].join('');
    document.head.appendChild(style);
});
</script>
"""

with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Remove previous injection if any
if '<!-- ACCOUNT_JS -->' in content:
    import re
    content = re.sub(r'<!-- ACCOUNT_JS -->[\s\S]*?<!-- /ACCOUNT_JS -->', '', content)

# Find and replace the closing body tag (handle both LF and CRLF)
old_count = content.count('</body>')
if old_count == 0:
    print("ERROR: </body> not found! File may have wrong encoding.")
else:
    injection = '<!-- ACCOUNT_JS -->' + js_block + '<!-- /ACCOUNT_JS -->\n</body>'
    content = content.replace('</body>', injection, 1)
    
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)

    # Verify
    with codecs.open(filepath, 'r', 'utf-8') as f:
        check = f.read()
    if 'switchAccountTab' in check:
        print("SUCCESS: switchAccountTab found in file!")
    else:
        print("ERROR: injection failed - function not found")
