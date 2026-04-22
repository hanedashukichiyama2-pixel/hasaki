import shutil
import codecs
import re

src = r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\thuong-hieu.html'
dst = r'c:\xampp\htdocs\hasaki\thuong-hieu.html'

shutil.copyfile(src, dst)

with codecs.open(dst, 'r', 'utf-8') as f:
    content = f.read()

content = content.replace('href="he-thong-cua-hang.html"', 'href="https://hotro.hasaki.vn/he-thong-cua-hang.html?is_spa=0&is_dermahair=0&district_id=0&province_id=0" target="_blank"')

if '.login-modal-overlay' not in content:
    modal_css = '''
/* LOGIN / REGISTER MODAL */
.login-modal-overlay {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.55);
    z-index: 99999;
    display: flex;
    align-items: center;
    justify-content: center;
}
.login-modal-content {
    background: #fff;
    border-radius: 16px;
    width: 480px;
    max-width: 95vw;
    max-height: 90vh;
    overflow-y: auto;
    padding: 32px 36px;
    position: relative;
    box-shadow: 0 20px 60px rgba(0,0,0,0.25);
    animation: modalSlideIn 0.25s ease;
}
@keyframes modalSlideIn {
    from { opacity: 0; transform: translateY(-20px); }
    to   { opacity: 1; transform: translateY(0); }
}
.login-modal-close {
    position: absolute;
    top: 16px;
    right: 20px;
    font-size: 20px;
    cursor: pointer;
    color: #999;
    line-height: 1;
    transition: color 0.2s;
}
.login-modal-close:hover { color: #333; }
'''
    pos = content.rfind('</style>')
    if pos != -1:
        content = content[:pos] + modal_css + content[pos:]

with codecs.open(dst, 'w', 'utf-8') as f:
    f.write(content)
print('Restored and patched thuong-hieu.html')
