import pandas as pd
import json

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx', nrows=5)
    
    dump = {
        'columns': df.columns.tolist(),
        'first_row': df.head(1).to_dict(orient='records')[0]
    }
    
    with open('excel_dump.txt', 'w', encoding='utf-8') as f:
        json.dump(dump, f, ensure_ascii=False, indent=2)
    print("Dump successful.")
except Exception as e:
    print(f"Error: {e}")
