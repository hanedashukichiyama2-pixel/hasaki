with open(r'C:\xampp\htdocs\hasaki\submenus_extra.html', 'r', encoding='utf-8') as f:
    extra = f.read()

with open(r'C:\xampp\htdocs\hasaki\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

anchor = '                        </div>\n                    </li>'
if anchor in content:
    content = content.replace(anchor, extra + '\n' + anchor, 1)
    with open(r'C:\xampp\htdocs\hasaki\index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("SUCCESS")
else:
    print("ANCHOR NOT FOUND")
    idx = content.rfind('mega-cscn')
    print(repr(content[idx+100:idx+350]))
