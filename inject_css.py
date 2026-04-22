import codecs

css_content = """
/* --- Login Dropdown --- */
.has-dropdown {
    padding-bottom: 25px; /* Increase padding to create a bridge for hover */
    margin-bottom: -25px;
}

.auth-dropdown {
    display: none;
    position: absolute;
    top: 45px;
    right: 0;
    width: 320px;
    background: #fff;
    border: 1px solid #e0e0e0;
    border-radius: 4px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    z-index: 1000;
    padding: 15px;
    cursor: default;
    color: #333;
}

.has-dropdown:hover .auth-dropdown {
    display: block;
}

.auth-dropdown::before {
    content: '';
    position: absolute;
    top: -6px;
    right: 25px;
    width: 12px;
    height: 12px;
    background: #fff;
    border-top: 1px solid #e0e0e0;
    border-left: 1px solid #e0e0e0;
    transform: rotate(45deg);
}

.auth-dropdown-header {
    font-size: 14px;
    margin-bottom: 12px;
    color: #333;
    font-weight: normal;
}

.auth-dropdown-social {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.facebook-btn-dd {
    background: #4267b2;
    color: #fff;
    border: none;
    border-radius: 4px;
    padding: 10px;
    font-size: 14px;
    cursor: pointer;
    display: flex;
    align-items: center;
    border: 1px solid #4267b2;
}

.facebook-btn-dd span {
    flex: 1;
    text-align: center;
}

.facebook-btn-dd i {
    width: 20px;
}

.google-btn-dd {
    background: #fff;
    color: #333;
    border: 1px solid #ccc;
    border-radius: 4px;
    padding: 10px;
    font-size: 14px;
    cursor: pointer;
    display: flex;
    align-items: center;
}

.google-btn-dd span {
    flex: 1;
    text-align: center;
}

.google-btn-dd img {
    width: 18px;
    height: 18px;
}

.auth-divider {
    text-align: center;
    margin: 15px 0;
    position: relative;
}

.auth-divider::before {
    content: '';
    position: absolute;
    left: 0;
    top: 50%;
    width: 100%;
    height: 1px;
    background: #e0e0e0;
    z-index: 1;
}

.auth-divider span {
    background: #fff;
    padding: 0 10px;
    color: #333;
    font-size: 14px;
    position: relative;
    z-index: 2;
}

.btn-hasaki-login {
    background: #466c54;
    color: #fff;
    display: block;
    width: 100%;
    padding: 12px;
    text-align: center;
    border-radius: 20px;
    font-weight: bold;
    text-decoration: none;
    margin-bottom: 15px;
    font-size: 14px;
}

.btn-hasaki-login:hover {
    background: #32503d;
}

.auth-dropdown-footer {
    text-align: center;
    font-size: 14px;
    color: #333;
}

.auth-dropdown-footer a {
    color: #466c54;
    font-weight: bold;
    text-decoration: none;
    margin-left: 5px;
}
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\assets\css\style.css', 'a', 'utf-8') as f:
    f.write(css_content)

print("CSS appended to style.css")
