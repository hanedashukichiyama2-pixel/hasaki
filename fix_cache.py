import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect('45.119.83.233', username='root', password='nSmaPGEY39', timeout=15)

# New nginx config with no-cache for HTML files
new_config = """server {
    listen 80;
    server_name kiotviet.test9.io.vn;

    root /var/www/kiotviet.test9.io.vn;
    index index.html index.htm;

    # Disable caching for HTML files
    location ~* \\.html$ {
        add_header Cache-Control "no-store, no-cache, must-revalidate, proxy-revalidate, max-age=0";
        add_header Pragma "no-cache";
        add_header Expires "0";
        try_files $uri $uri/ =404;
    }

    # Cache CSS/JS/images for 1 day
    location ~* \\.(css|js|png|jpg|jpeg|gif|ico|svg)$ {
        expires 1d;
        add_header Cache-Control "public, max-age=86400";
        try_files $uri $uri/ =404;
    }

    location / {
        try_files $uri $uri/ =404;
    }
}
"""

# Write new config
cmd = f"cat > /etc/nginx/sites-available/kiotviet.test9.io.vn << 'NGINXEOF'\n{new_config}\nNGINXEOF"
stdin, stdout, stderr = client.exec_command(cmd)
stdout.channel.recv_exit_status()

# Test nginx config
stdin2, stdout2, stderr2 = client.exec_command("nginx -t 2>&1")
result = stdout2.read().decode()
print("Nginx test:", result)

# Reload nginx
stdin3, stdout3, stderr3 = client.exec_command("nginx -s reload 2>&1")
reload_result = stdout3.read().decode() + stderr3.read().decode()
print("Nginx reload:", reload_result or "OK")

client.close()
print("Cache headers configured!")
