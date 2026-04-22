import codecs

css_content = """
/* --- Login Modal Overrides --- */
.login-modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: rgba(0,0,0,0.5);
    z-index: 10000;
    display: flex;
    justify-content: center;
    align-items: center;
}

.login-modal-content {
    background: #fff;
    width: 600px;
    border-radius: 20px;
    padding: 30px;
    position: relative;
    box-shadow: 0 4px 20px rgba(0,0,0,0.15);
}

.login-modal-close {
    position: absolute;
    top: -15px;
    right: -15px;
    background: #666;
    color: #fff;
    width: 36px;
    height: 36px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    cursor: pointer;
    font-size: 18px;
}

.login-modal-close:hover {
    background: #333;
}

.login-input {
    width: 100%;
    padding: 16px 20px;
    margin-bottom: 20px;
    background: #f4f5f5;
    border: none;
    border-radius: 25px;
    font-size: 16px;
    outline: none;
    color: #555;
}

.login-input::placeholder {
    color: #999;
}

.login-options {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\assets\css\style.css', 'a', 'utf-8') as f:
    f.write(css_content)

print("CSS appended to style.css")
