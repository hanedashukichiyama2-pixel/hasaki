import codecs

with codecs.open('admin.html', 'r', 'utf-8') as f:
    html = f.read()

# Replace the old initCharts function with a robust version
# that uses querySelector and handles null canvases
old_initcharts = """function initCharts(){
    const ctx1=document.getElementById('revenueChart').getContext('2d');
    new Chart(ctx1,{type:'line',data:{labels:['T2','T3','T4','T5','T6','T7','CN'],datasets:[{label:'Doanh thu (triệu đ)',data:[22.4,18.6,31.2,25.8,28.1,42.3,15.9],borderColor:'#2d6a4f',backgroundColor:'rgba(45,106,79,0.1)',borderWidth:2.5,pointBackgroundColor:'#2d6a4f',tension:0.4,fill:true}]},options:{responsive:true,plugins:{legend:{display:false}},scales:{y:{ticks:{callback:v=>v+'M'},grid:{color:'#f0f0f0'}},x:{grid:{display:false}}}}});

    const ctx2=document.getElementById('categoryChart').getContext('2d');
    new Chart(ctx2,{type:'doughnut',data:{labels:['Bánh kẹo','Đồ uống','Gia vị','Chăm sóc','Khác'],datasets:[{data:[35,25,18,14,8],backgroundColor:['#2d6a4f','#f58220','#3498db','#9b59b6','#e74c3c'],borderWidth:0}]},options:{responsive:true,plugins:{legend:{position:'bottom'}},cutout:'65%'}});
}"""

new_initcharts = """var _chartsInited = false;
function initCharts(){
    if(_chartsInited) return;
    var c1 = document.getElementById('revenueChart');
    var c2 = document.getElementById('categoryChart');
    if(!c1 || !c2){ 
        console.warn('Canvas elements not found, retrying in 300ms...');
        setTimeout(initCharts, 300);
        return;
    }
    _chartsInited = true;
    try {
        new Chart(c1.getContext('2d'),{type:'line',data:{labels:['Thứ 2','Thứ 3','Thứ 4','Thứ 5','Thứ 6','Thứ 7','CN'],datasets:[{label:'Doanh thu (triệu đ)',data:[22.4,18.6,31.2,25.8,28.1,42.3,15.9],borderColor:'#2d6a4f',backgroundColor:'rgba(45,106,79,0.12)',borderWidth:2.5,pointBackgroundColor:'#2d6a4f',pointRadius:5,tension:0.4,fill:true}]},options:{responsive:true,maintainAspectRatio:true,plugins:{legend:{display:false}},scales:{y:{ticks:{callback:function(v){return v+'M';}},grid:{color:'#f0f0f0'}},x:{grid:{display:false}}}}});
        new Chart(c2.getContext('2d'),{type:'doughnut',data:{labels:['Bánh kẹo','Đồ uống','Gia vị','Chăm sóc','Khác'],datasets:[{data:[35,25,18,14,8],backgroundColor:['#2d6a4f','#f58220','#3498db','#9b59b6','#e74c3c'],borderWidth:0}]},options:{responsive:true,maintainAspectRatio:true,plugins:{legend:{position:'bottom'}},cutout:'65%'}});
        console.log('Charts initialized successfully!');
    } catch(err) {
        console.error('Chart init error:', err);
        _chartsInited = false;
    }
}"""

if old_initcharts in html:
    html = html.replace(old_initcharts, new_initcharts)
    print("Replaced initCharts function")
else:
    # Try to find it by partial match
    idx = html.find("function initCharts(){")
    if idx == -1:
        idx = html.find("function initCharts()")
    print(f"initCharts found at: {idx}")
    if idx >= 0:
        print(repr(html[idx:idx+300]))
    else:
        print("ERROR: Could not find initCharts function at all!")

# Also update the doLogin handler to call initCharts with a bigger delay
html = html.replace(
    "setTimeout(function(){ try{ initCharts(); }catch(e){console.error(e);} }, 200);",
    "setTimeout(function(){ try{ initCharts(); }catch(e){console.error(e);} }, 500);"
)

with codecs.open('admin.html', 'w', 'utf-8') as f:
    f.write(html)
print("Done!")
