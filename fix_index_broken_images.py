import re
import codecs

categories_data = [
    {"name": "Nước Ngọt", "img": "https://images.unsplash.com/photo-1622483767028-3f66f32aef97?w=250&q=80", "link": "nuoc-ngot.html"},
    {"name": "Sữa Tươi", "img": "https://images.unsplash.com/photo-1550583724-b2692b85b150?w=250&q=80", "link": "sua.html"},
    {"name": "Bia", "img": "https://images.unsplash.com/photo-1620311756555-4e7cb8a994cb?w=250&q=80", "link": "bia.html"},
    {"name": "Dầu Ăn", "img": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=250&q=80", "link": "dau-an.html"},
    {"name": "Xốt & Tương", "img": "https://images.unsplash.com/photo-1512152272829-e3139592d56f?w=250&q=80", "link": "xot-tuong.html"},
    {"name": "Bánh Snack", "img": "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=250&q=80", "link": "banh-keo-snack.html"},
    {"name": "Nước Giặt", "img": "https://images.unsplash.com/photo-1610557892470-55d9e80c0bce?w=250&q=80", "link": "nuoc-giat-xa.html"},
    {"name": "Sữa Tắm", "img": "https://images.unsplash.com/photo-1583997052301-0042b450dcdb?w=250&q=80", "link": "sua-tam.html"},
    {"name": "Nước Hoa", "img": "https://images.unsplash.com/photo-1541643600914-78b084683601?w=250&q=80", "link": "nuoc-hoa.html"},
    {"name": "Tẩy Rửa", "img": "https://images.unsplash.com/photo-1585421514738-01798e348b17?w=250&q=80", "link": "tay-rua.html"}
]

brands_data = [
    {"name": "Omo", "bg": "https://images.unsplash.com/photo-1610557892470-55d9e80c0bce?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/e74c3c?text=OMO"},
    {"name": "Lifebuoy", "bg": "https://images.unsplash.com/photo-1584824486509-112e4181a179?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/e74c3c?text=Lifebuoy"},
    {"name": "Sunlight", "bg": "https://images.unsplash.com/photo-1585421514738-01798e348b17?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/27ae60?text=Sunlight"},
    {"name": "Coca Cola", "bg": "https://images.unsplash.com/photo-1622483767028-3f66f32aef97?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/c0392b?text=Coca-Cola"},
    {"name": "Pepsi", "bg": "https://images.unsplash.com/photo-1629851163454-e910bdac8507?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/2980b9?text=Pepsi"},
    {"name": "Chocopie", "bg": "https://images.unsplash.com/photo-1563729784474-d77dbb933a9e?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/c0392b?text=Chocopie"},
    {"name": "Nam Ngư", "bg": "https://images.unsplash.com/photo-1550414903-8d6978ebae59?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/d35400?text=Nam+Ngu"},
    {"name": "Hảo Hảo", "bg": "https://images.unsplash.com/photo-1599487405902-601e3895e54d?w=400&q=80", "logo": "https://placehold.co/120x60/ecf0f1/e67e22?text=Hao+Hao"}
]


def rebuild(html_path):
    with codecs.open(html_path, 'r', 'utf-8') as f:
        html = f.read()

    # Build Categories HTML
    cats_html = ""
    for c in categories_data:
        cats_html += f'''                    <a href="{c['link']}" class="category-item" style="text-decoration:none; color:inherit; display:flex; flex-direction:column; align-items:center;">
                        <img src="{c['img']}" alt="{c['name']}" style="width:100px;height:100px;object-fit:cover;border-radius:12px;margin-bottom:8px;">
                        <span style="font-size:13px;font-weight:600;text-align:center;">{c['name']}</span>
                    </a>\n'''

    # Build Brands HTML
    brand_banner = "https://images.unsplash.com/photo-1542838132-92c53300491e?w=800&q=80"
    brands_html = ""
    for b in brands_data:
        brands_html += f'''                        <div class="brand-item">
                            <img src="{b['bg']}" alt="{b['name']}" class="brand-bg" style="width:100%;height:100%;object-fit:cover;">
                            <div class="brand-logo-card">
                                <img src="{b['logo']}" alt="{b['name']} Logo" style="max-height:40px;">
                            </div>
                        </div>\n'''

    brands_container_html = f'''                    <div class="brands-left-banner">
                        <img src="{brand_banner}"
                            alt="Brand Banner" style="width: 100%; height: 100%; object-fit: cover; border-radius: 8px;">
                    </div>
                    <div class="brands-grid">
{brands_html}                    </div>'''


    # Replace DOM Categories
    pat_cat = r'(<h3 class="section-title">Danh mục</h3>\s*<div class="category-grid">)(.*?)(</div>\s*</div>\s*</section>)'
    html = re.sub(pat_cat, rf'\g<1>\n{cats_html}                \g<3>', html, flags=re.DOTALL)

    # Replace DOM Brands
    pat_brand = r'(<div class="section-header">.*?</div>\s*<div class="brands-container">)(.*?)(</div>\s*</div>\s*</section>)'
    html = re.sub(pat_brand, rf'\g<1>\n{brands_container_html}\n                \g<3>', html, flags=re.DOTALL)

    with codecs.open(html_path, 'w', 'utf-8') as f:
        f.write(html)
    print(f"Updated {html_path}")


rebuild('c:\\xampp\\htdocs\\hasaki\\index.html')
