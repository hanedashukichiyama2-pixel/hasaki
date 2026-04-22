import codecs

with codecs.open('admin.html', 'r', 'utf-8') as f:
    html = f.read()

# Find the initCharts function using character search
start_marker = 'function initCharts() {'
end_marker = '// ===== CLOCK ====='

start = html.find(start_marker)
end = html.find(end_marker)

if start == -1 or end == -1:
    print(f"start: {start}, end: {end}")
    # Try alternate markers
    start_marker = 'function initCharts'
    start = html.find(start_marker)
    print(f"Found initCharts at {start}")
    if start == -1:
        # print lines around the area
        area = html[50000:50500]
        print(repr(area))
    else:
        print(repr(html[start:start+300]))
else:
    # Extract and replace
    old_fn = html[start:end]
    print(f"Found initCharts block ({len(old_fn)} chars), replacing...")
    
    new_fn = '''var _chartsInited = false;
function initCharts() {
    if(_chartsInited) return;
    var c1 = document.getElementById('revenueChart');
    var c2 = document.getElementById('categoryChart');
    if(!c1 || !c2){
        setTimeout(initCharts, 300);
        return;
    }
    _chartsInited = true;
    new Chart(c1.getContext('2d'), {
        type: 'line',
        data: {
            labels: ['Thứ 2','Thứ 3','Thứ 4','Thứ 5','Thứ 6','Thứ 7','CN'],
            datasets: [{
                label: 'Doanh thu',
                data: [22.4, 18.6, 31.2, 25.8, 28.1, 42.3, 15.9],
                borderColor: '#2d6a4f',
                backgroundColor: 'rgba(45,106,79,0.1)',
                borderWidth: 2.5,
                pointBackgroundColor: '#2d6a4f',
                pointRadius: 5,
                tension: 0.4,
                fill: true
            }]
        },
        options: {
            responsive: true,
            plugins: { legend: { display: false } },
            scales: {
                y: { ticks: { callback: function(v){ return v + 'M'; } }, grid: { color: '#f0f0f0' } },
                x: { grid: { display: false } }
            }
        }
    });
    new Chart(c2.getContext('2d'), {
        type: 'doughnut',
        data: {
            labels: ['Bánh kẹo','Đồ uống','Gia vị','Chăm sóc','Khác'],
            datasets: [{ data: [35,25,18,14,8], backgroundColor: ['#2d6a4f','#f58220','#3498db','#9b59b6','#e74c3c'], borderWidth: 0 }]
        },
        options: { responsive: true, plugins: { legend: { position: 'bottom' } }, cutout: '65%' }
    });
}

'''
    html = html[:start] + new_fn + html[end:]
    with codecs.open('admin.html', 'w', 'utf-8') as f:
        f.write(html)
    print("Done!")
