import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect('45.119.83.233', username='root', password='nSmaPGEY39', timeout=15)

cmd = "grep -n 'hot_deals\\|HOT DEALS\\|thuong-hieu' /var/www/kiotviet.test9.io.vn/index.html | head -20"
stdin, stdout, stderr = client.exec_command(cmd)
print(stdout.read().decode())
print(stderr.read().decode())
client.close()
