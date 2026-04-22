import codecs
text = codecs.open(r'c:\xampp\htdocs\hasaki\admin.html', 'r', 'utf-8').read()

print("Is page-kol-campaign in text?", 'page-kol-campaign' in text)
print("Is page-kol-analytics in text?", 'page-kol-analytics' in text)
print("Where is page-kol-campaign?", text.find('page-kol-campaign'))
print("Where is page-kol-analytics?", text.find('page-kol-analytics'))
