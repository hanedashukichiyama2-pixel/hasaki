# inject_deal_cards.py
with open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'r', encoding='utf-8') as f:
    content = f.read()

deal_card_template = """
                <!-- Deal Card -->
                <div class="deal-card">
                    <img src="assets/images/partner-nowfree.png" class="deal-brand-tag" alt="NowFree" onerror="this.style.display='none'">
                    <span class="deal-discount-pill">-27 %</span>
                    
                    <div class="deal-img-wrapper">
                        <img src="https://placehold.co/400x400/eeeeee/333333?text=Product" class="deal-img" alt="Product Image">
                        <div class="deal-gift-overlay">Qu\u00e0 t\u1eb7ng: S\u1eefa R\u1eeda M\u1eb7t Cerave 30ml<br>(SL c\u00f3 h\u1ea1n)</div>
                    </div>
                    
                    <div class="deal-info">
                        <div class="deal-price-block">
                            <span class="deal-current-price">360.000 \u20ab</span>
                            <span class="deal-old-price">490.000 \u20ab</span>
                        </div>
                        <div class="deal-brand">CeraVe</div>
                        <div class="deal-title">S\u1eefa R\u1eeda M\u1eb7t CeraVe S\u1ea1ch S\u00e2u Cho Da Th\u01b0\u1eddng \u0110\u1ebfn Da D\u1ea7u 473ml Foaming Cleanser</div>
                        
                        <div class="deal-rating">
                            <div class="deal-rating-left">
                                <span class="deal-stars"><i class="fas fa-star"></i> 4.9</span>
                                <span class="deal-reviews">(116)</span>
                            </div>
                            <span class="deal-sold"><i class="fas fa-shopping-cart"></i> 1.4k/th\u00e1ng</span>
                        </div>
                        
                        <div class="deal-progress-container">
                            <div class="deal-progress-bar" style="width: 50%;"></div>
                            <div class="deal-progress-text">
                                <span>c\u00f2n 0 ng\u00e0y 01:53:24</span>
                                <span>50%</span>
                            </div>
                        </div>
                        
                        <div class="deal-promo-label">Bill Cerave 399K T\u1eb7ng T\u00fai Laptop Cerave</div>
                    </div>
                    <button class="deal-btn-add">TH\u00caM V\u00c0O GI\u1ece H\u00c0NG</button>
                </div>
"""

import re

# Multiply card 40 times to fill 8 rows x 5 columns
deal_cards = deal_card_template * 40

# Replace the inner contents of deals-grid
pattern = r'(<div class="deals-grid">).*?(            <!-- Pagination -->)'
if re.search(pattern, content, re.DOTALL):
    content = re.sub(pattern, rf'\g<1>\n{deal_cards}\n            </div>\n\g<2>', content, flags=re.DOTALL)
    with open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("SUCCESS: 40 cards injected.")
else:
    print("Deals grid not found!")
