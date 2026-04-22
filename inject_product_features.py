import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. Inject the modalAddProduct HTML right before </body>
MODAL_HTML = """
    <!-- ADD/EDIT PRODUCT MODAL -->
    <div class="modal-overlay" id="modalAddProduct">
        <div class="modal-content" style="max-width:500px;">
            <div class="modal-header">
                <h3 id="productModalTitle">Thêm sản phẩm mới</h3>
                <span class="modal-close" onclick="closeModal('modalAddProduct'); document.getElementById('productForm').reset();">&times;</span>
            </div>
            <div class="modal-body">
                <form id="productForm">
                    <input type="hidden" id="editProductIndex" value="-1">
                    <div class="form-row">
                        <label>Tên sản phẩm</label>
                        <input type="text" id="pName" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                    </div>
                    <div class="form-row">
                        <label>Danh mục</label>
                        <select id="pCat" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                            <option>Bánh kẹo & Snack</option>
                            <option>Đồ uống</option>
                            <option>Gia vị</option>
                            <option>Chăm sóc cá nhân</option>
                            <option>Khác</option>
                        </select>
                    </div>
                    <div style="display:flex;gap:15px;margin-bottom:15px;">
                        <div class="form-row" style="flex:1;">
                            <label>Giá (VNĐ)</label>
                            <input type="text" id="pPrice" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                        </div>
                        <div class="form-row" style="flex:1;">
                            <label>Tồn kho</label>
                            <input type="number" id="pStock" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                        </div>
                    </div>
                    <div class="form-row">
                        <label>Trạng thái</label>
                        <select id="pStatus" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                            <option value="active">Hoạt động</option>
                            <option value="inactive">Tạm ngưng</option>
                            <option value="pending">Chờ duyệt</option>
                        </select>
                    </div>
                </form>
            </div>
            <div class="modal-footer" style="display:flex;justify-content:flex-end;gap:10px;margin-top:20px;">
                <button class="btn-sm" style="background:#eee;color:#333;border:none;padding:8px 16px;border-radius:6px;cursor:pointer;" onclick="closeModal('modalAddProduct'); document.getElementById('productForm').reset();">Hủy</button>
                <button class="btn-sm btn-success" style="padding:8px 16px;" onclick="saveProduct()">Lưu sản phẩm</button>
            </div>
        </div>
    </div>
"""

if 'modalAddProduct' not in text:
    text = text.replace('</body>', MODAL_HTML + '\n</body>')


# 2. Add functionality to productsData logic and render logic
# We need to change renderData to filter based on search strings, and create edit/delete triggers.

# Find renderData function
SEARCH_JS = """
        // ===== PRODUCT CRUD & FILTER =====
        var currentProductCat = 'Tất cả danh mục';
        var currentProductSearch = '';

        function renderProducts() {
            var pb = document.getElementById('productsBody');
            if (!pb) return;
            
            var filtered = productsData.map(function(r, i) {
                return { row: r, originalIndex: i };
            }).filter(function(item) {
                var r = item.row;
                var matchCat = (currentProductCat === 'Tất cả danh mục' || r[1] === currentProductCat);
                var matchSearch = r[0].toLowerCase().indexOf(currentProductSearch.toLowerCase()) !== -1;
                return matchCat && matchSearch;
            });

            pb.innerHTML = filtered.map(function (item) {
                var r = item.row;
                var idx = item.originalIndex;
                return '<tr><td><div style="width:40px;height:40px;background:var(--bg-color);border-radius:8px;display:flex;align-items:center;justify-content:center;"><i class="fas fa-box" style="color:#aaa;"></i></div></td>' +
                    '<td>' + r[0] + '</td><td>' + r[1] + '</td><td><b style="color:#e74c3c;">' + r[2] + '</b></td>' +
                    '<td>' + (r[3] == 0 ? '<span style="color:#e74c3c;font-weight:700;">Hết hàng</span>' : r[3]) + '</td>' +
                    '<td>' + statusBadge(r[4]) + '</td>' +
                    '<td><div style="display:flex;gap:6px;align-items:center;"><button class="btn-sm btn-warning" style="font-size:11px;padding:4px 8px;" onclick="editProduct(' + idx + ')"><i class="fas fa-edit"></i></button>' +
                    '<button class="btn-sm btn-danger" style="font-size:11px;padding:4px 8px;" onclick="deleteProduct(' + idx + ')"><i class="fas fa-trash"></i></button></div></td></tr>';
            }).join('');
            
            if (filtered.length === 0) {
                pb.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:20px;color:#888;">Không tìm thấy sản phẩm nào phù hợp!</td></tr>';
            }
        }

        function saveProduct() {
            var name = document.getElementById('pName').value.trim();
            var cat = document.getElementById('pCat').value;
            var price = document.getElementById('pPrice').value.trim();
            var stock = parseInt(document.getElementById('pStock').value) || 0;
            var status = document.getElementById('pStatus').value;

            if(!name || !price) {
                alert("Vui lòng điền đủ Tên và Giá!");
                return;
            }

            var idx = parseInt(document.getElementById('editProductIndex').value);
            if (idx >= 0) {
                // Edit
                productsData[idx] = [name, cat, price, stock, status];
                showToast('Đã cập nhật sản phẩm thành công!');
            } else {
                // Add
                productsData.unshift([name, cat, price, stock, status]);
                showToast('Đã thêm sản phẩm thành công!');
            }
            
            closeModal('modalAddProduct');
            document.getElementById('productForm').reset();
            renderProducts();
        }

        function editProduct(idx) {
            var r = productsData[idx];
            document.getElementById('editProductIndex').value = idx;
            document.getElementById('pName').value = r[0];
            
            // Handle select
            var catOptions = document.getElementById('pCat').options;
            for(var i=0; i<catOptions.length; i++) {
                if(catOptions[i].value === r[1]) catOptions[i].selected = true;
            }
            
            document.getElementById('pPrice').value = r[2];
            document.getElementById('pStock').value = r[3];
            document.getElementById('pStatus').value = r[4];
            
            document.getElementById('productModalTitle').textContent = 'Chỉnh sửa sản phẩm';
            openModal('modalAddProduct');
        }

        function deleteProduct(idx) {
            if (confirm("Chắc chắn muốn xóa sản phẩm này?")) {
                productsData.splice(idx, 1);
                showToast('Đã xóa sản phẩm!');
                renderProducts();
            }
        }
        
        document.addEventListener('DOMContentLoaded', function() {
            var productSearch = document.querySelector('#page-products .filter-bar input[type="text"]');
            if (productSearch) {
                productSearch.addEventListener('keyup', function(e) {
                    currentProductSearch = e.target.value;
                    renderProducts();
                });
            }
            
            var productCat = document.querySelector('#page-products .filter-bar select');
            if (productCat) {
                productCat.addEventListener('change', function(e) {
                    currentProductCat = e.target.value;
                    renderProducts();
                });
            }
        });
"""

if 'function renderProducts()' not in text:
    text = text.replace('    </script>\n</body>', SEARCH_JS + '    </script>\n</body>')
    text = text.replace('    </script>\r\n</body>', SEARCH_JS + '    </script>\r\n</body>')

# In renderData, we need to call renderProducts() instead of manual rendering for productsBody.
# Look for the product chunk and comment it out or delete it.
start_pb = text.find("var pb = document.getElementById('productsBody');")
end_pb = text.find("var kg = document.getElementById('kolGrid');")

if start_pb != -1 and end_pb != -1:
    old_pb_code = text[start_pb:end_pb]
    # Replace it with simple function call
    text = text[:start_pb] + "renderProducts();\n            " + text[end_pb:]

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Product CRUD logic integrated")
