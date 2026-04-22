import codecs
import re
import random

fp = r'c:\xampp\htdocs\hasaki\admin.html'
with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# Current data
# var ordersData = [
#     ['#HS001', 'Nguyen Thi An', '0901111222', 'Nuoc giat OMO 3kg', '125.000 d', 'Hoan thanh'],
#     ...
# ];

names = ['Tran Van Binh', 'Le Quoc Toan', 'Pham Huy', 'Vu Thi Mai', 'Nguyen Ngoc Anh', 'Dinh Tuan Anh', 'Hoang Minh', 'Bui Thu Tra', 'Ngo Thanh Tu']
phones = ['090', '091', '098', '088', '093', '034']
products = ['Sua rua mat Cerave 236ml', 'Nuoc tay trang Bioderma 500ml', 'Kem chong nang La Roche Posay', 'Serum B5 GoodnDoc', 'Kem duong am Neutrogena', 'Bong tay trang Silcot', 'Xit khoang Vichy 300ml', 'Son Mac Ruby Woo', 'Mascara Maybelline', 'Chi ke may Innisfree']
statuses = ['Hoan thanh', 'Dang xu ly', 'Cho xac nhan']

new_orders = []
for i in range(6, 26): # 20 more rows
    id_str = f"'#HS{i:03d}'"
    name = f"'{random.choice(names)}'"
    phone = f"'{random.choice(phones)}{random.randint(1000000, 9999999)}'"
    prod = f"'{random.choice(products)}'"
    price = f"'{random.randint(50, 400)}.000 d'"
    status = f"'{random.choice(statuses)}'"
    
    row = f"            [{id_str}, {name}, {phone}, {prod}, {price}, {status}],"
    new_orders.append(row)

new_rows_str = '\n'.join(new_orders)

# Inject after #HS005
target = "['#HS005', 'Hoang Yen', '0977111888', 'Sua Vinamilk 180ml x10', '65.000 d', 'Huy'],"

if target in text:
    text = text.replace(target, target + '\n' + new_rows_str)
    with codecs.open(fp, 'w', 'utf-8') as f:
        f.write(text)
    print("SUCCESS: 20 more rows added")
else:
    print("FAILED: Could not find target string")

