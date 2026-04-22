import codecs

with codecs.open(r'C:\xampp\htdocs\hasaki\khuyen-mai-dac-biet.html', 'r', 'utf-8') as f:
    html = f.read()

# 1. Fix spacing stuck error
html = html.replace('<span>KHUYẾN</span>MÃI', '<span>KHUYẾN</span> MÃI')

# 2. Add overflow hidden to the CSS class just in case
html = html.replace('.dh-service-img {\n            height: 160px;', '.dh-service-img {\n            height: 160px;\n            overflow: hidden;\n            padding: 0 !important;')

# 3. Replace Emojis with Unsplash category images
img_style = 'width:100%;height:100%;object-fit:cover;object-position:center;'

img1 = f'<div class="dh-service-img" style="background:white;"><img src="https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80" style="{img_style}" alt="Gia vị"></div>'
html = html.replace('<div class="dh-service-img">💆</div>', img1)

img2 = f'<div class="dh-service-img" style="background:white;"><img src="https://images.unsplash.com/photo-1622543925917-763c34d1a86e?w=400&q=80" style="{img_style}" alt="Đồ uống"></div>'
html = html.replace('<div class="dh-service-img">🧴</div>', img2)

img3 = f'<div class="dh-service-img" style="background:white;"><img src="https://images.unsplash.com/photo-1543329241-11a547b74681?w=400&q=80" style="{img_style}" alt="Bánh kẹo"></div>'
html = html.replace('<div class="dh-service-img">✨</div>', img3)

img4 = f'<div class="dh-service-img" style="background:white;"><img src="https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=400&q=80" style="{img_style}" alt="Chăm sóc"></div>'
html = html.replace('<div class="dh-service-img">🌿</div>', img4)

with codecs.open(r'C:\xampp\htdocs\hasaki\khuyen-mai-dac-biet.html', 'w', 'utf-8') as f:
    f.write(html)
print("Typography fixed and visual image covers injected successfully!")
