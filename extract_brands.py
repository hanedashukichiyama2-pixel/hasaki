import pandas as pd
import re
from collections import Counter

df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
df = df.dropna(subset=['Tên hàng'])

# Common generic grocery prefixes to skip or combine
generics = ['mì', 'nước', 'bánh', 'kẹo', 'sữa', 'trà', 'bia', 'dầu', 'bột', 'gạo', 'tương', 'xúc xích', 'thực phẩm', 'đồ hộp', 'mắm', 'kem', 'giấy', 'trái', 'trứng']
generics_set = set(generics)

brands = []
for name in df['Tên hàng'].astype(str):
    parts = name.split()
    if not parts: continue
    
    # Very naive brand extraction
    # Heuristic: Find first proper noun or second word if first is generic
    first = (parts[0] + ' ' + parts[1]) if len(parts) > 1 and parts[0].lower() in generics_set else parts[0]
    first = first.replace('+', '').replace('-', '')
    
    brands.append(first.title())

# Group and count
c = Counter(brands)
print("Top 50 brands extracted:")
for b, count in c.most_common(50):
    print(f"- {b}({count})")

# Prepare a struct mapping first letter to brands
from string import ascii_uppercase
alphabet_map = {letter: [] for letter in ascii_uppercase}
alphabet_map['0-9'] = []

for b in set(brands):
    if not b: continue
    initial = b[0].upper()
    if initial in ascii_uppercase:
        if b not in alphabet_map[initial]:
            alphabet_map[initial].append(b)
    elif initial.isdigit():
        if b not in alphabet_map['0-9']:
            alphabet_map['0-9'].append(b)

# Print a sample from A
print("\nBrands in A:")
print(alphabet_map['A'][:10])

