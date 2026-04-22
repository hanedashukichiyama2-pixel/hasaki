import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. Inject the modalViewOrder HTML right before </body>
ORDER_MODAL = """
    <!-- VIEW ORDER MODAL -->
    <div class="modal-overlay" id="modalViewOrder">
        <div class="modal-content" style="max-width:500px;">
            <div class="modal-header">
                <h3 id="orderModalTitle">Chi tiết đơn hàng</h3>
                <span class="modal-close" onclick="closeModal('modalViewOrder')">&times;</span>
            </div>
            <div class="modal-body">
                <div style="background:#f9f9f9;padding:15px;border-radius:8px;margin-bottom:15px;">
                    <p style="margin-bottom:8px;font-size:14px;"><strong style="display:inline-block;width:100px;">Khách hàng:</strong> <span id="vOrderName"></span></p>
                    <p style="margin-bottom:8px;font-size:14px;"><strong style="display:inline-block;width:100px;">SĐT:</strong> <span id="vOrderPhone"></span></p>
                    <p style="margin-bottom:8px;font-size:14px;"><strong style="display:inline-block;width:100px;">Trạng thái:</strong> <span id="vOrderStatus"></span></p>
                </div>
                <h5 style="margin-bottom:10px;color:#333;">Sản phẩm đã đặt</h5>
                <div style="border:1px solid #eee;border-radius:6px;padding:12px;">
                    <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px dashed #ddd;padding-bottom:10px;margin-bottom:10px;">
                        <div style="display:flex;align-items:center;gap:10px;">
                            <div style="width:40px;height:40px;background:var(--bg-color);border-radius:6px;display:flex;align-items:center;justify-content:center;"><i class="fas fa-box" style="color:#aaa;"></i></div>
                            <span style="font-weight:600;font-size:14px;" id="vOrderProduct"></span>
                        </div>
                        <span style="font-size:14px;">x1</span>
                    </div>
                    <div style="display:flex;justify-content:space-between;font-weight:700;font-size:16px;">
                        <span>Tổng cộng:</span>
                        <span style="color:#e74c3c;" id="vOrderTotal"></span>
                    </div>
                </div>
            </div>
            <div class="modal-footer" style="display:flex;justify-content:flex-end;gap:10px;margin-top:20px;">
                <button class="btn-sm btn-success" style="padding:8px 16px;" onclick="closeModal('modalViewOrder')">Đóng</button>
            </div>
        </div>
    </div>
"""

if 'modalViewOrder' not in text:
    text = text.replace('</body>', ORDER_MODAL + '\n</body>')

# 2. Add the JS logic to show it
JS_LOGIC = """
        window.viewOrder = function(idx) {
            var r = ordersData[idx];
            document.getElementById('orderModalTitle').textContent = 'Chi tiết đơn hàng ' + r[0];
            document.getElementById('vOrderName').textContent = r[1];
            document.getElementById('vOrderPhone').textContent = r[2];
            document.getElementById('vOrderProduct').textContent = r[3];
            document.getElementById('vOrderTotal').textContent = r[4];
            document.getElementById('vOrderStatus').innerHTML = statusBadge(r[5]);
            openModal('modalViewOrder');
        };
"""

if 'window.viewOrder =' not in text:
    text = text.replace('    </script>\n</body>', JS_LOGIC + '    </script>\n</body>')
    text = text.replace('    </script>\r\n</body>', JS_LOGIC + '    </script>\r\n</body>')

# 3. Modify renderData to call viewOrder instead of showToast
text = re.sub(
    r'onclick="showToast\(\\\'Xem don hang \'\s*\+\s*r\[0\]\s*\+\s*\'\\\'\)"',
    r'onclick="viewOrder(\' + i + \')"',
    text
)

# Alternative just in case it doesn't match perfectly
text = text.replace("onclick=\"showToast('Xem don hang ' + r[0] + '')\"", "onclick=\"viewOrder(' + i + ')\"")


with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Order viewing integration completed")
