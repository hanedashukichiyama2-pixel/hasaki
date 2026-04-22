with open(r'C:\xampp\htdocs\hasaki\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the exact sidebar text
idx = content.find('mega-sidebar')
sidebar_block = content[idx:idx+1500]
print(repr(sidebar_block))
