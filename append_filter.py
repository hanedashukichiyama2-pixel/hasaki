import codecs

content = """
window.setHMVSort = function(btn, type) {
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
    btn.classList.add('active');
    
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
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\assets\js\main.js', 'a', 'utf-8') as f:
    f.write(content)
print('Logic appended to main.js')
