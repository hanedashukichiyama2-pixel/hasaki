import codecs

with codecs.open('admin.html', 'r', 'utf-8-sig') as f:
    html = f.read()

# Replace the button onclick with an id-based approach
html = html.replace(
    'onclick="doLogin()"',
    'id="loginBtn"'
)

# Replace the onkeydown on the password field
html = html.replace(
    "onkeydown=\"if(event.key==='Enter')doLogin()\"",
    'id="loginPassField"'
)

# Also remove the old id from loginPass if it's still there
html = html.replace('id="loginPass"', 'id="loginPassField"')

# Inject a brand new script block right before </body>
new_script = """
<script>
// Clean login handler - no function declaration issues
(function(){
  function tryLogin(){
    var u = document.getElementById('loginUser') ? document.getElementById('loginUser').value : '';
    var p = document.getElementById('loginPassField') ? document.getElementById('loginPassField').value : '';
    u = u.replace(/^\\s+|\\s+$/g,'');
    p = p.replace(/^\\s+|\\s+$/g,'');
    if(u === 'admin' && p === 'admin123'){
      var overlay = document.getElementById('loginOverlay');
      var app = document.getElementById('adminApp');
      if(overlay) overlay.style.display = 'none';
      if(app){ app.style.display = 'flex'; }
      try{ initCharts(); } catch(e){}
      try{ renderData(); } catch(e){}
    } else {
      var err = document.getElementById('loginError');
      if(err) err.style.display = 'block';
    }
  }

  // Also override doLogin globally in case it's called from old code
  window.doLogin = tryLogin;

  document.addEventListener('DOMContentLoaded', function(){
    var btn = document.getElementById('loginBtn');
    if(btn) btn.addEventListener('click', tryLogin);
    var passField = document.getElementById('loginPassField');
    if(passField) passField.addEventListener('keydown', function(e){
      if(e.key==='Enter') tryLogin();
    });
  });
})();
</script>
"""

html = html.replace('</body>', new_script + '\n</body>')

with codecs.open('admin.html', 'w', 'utf-8') as f:
    f.write(html)

print('Done! Patched login with clean IIFE handler.')
print('Button has id=loginBtn:', 'id="loginBtn"' in html)
print('Password has id=loginPassField:', 'id="loginPassField"' in html)
