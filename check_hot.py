import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect('45.119.83.233', username='root', password='nSmaPGEY39', timeout=15)

cmd = "grep -n 'hd-hero\\|hd-events\\|countdown\\|hd-flash' /var/www/kiotviet.test9.io.vn/hot_deals.html | head -20"
stdin, stdout, stderr = client.exec_command(cmd)
print("hot_deals.html hero/countdown sections:")
print(stdout.read().decode())

cmd2 = "grep -n 'hd-hero' /var/www/kiotviet.test9.io.vn/assets/css/style.css | head -10"
stdin2, stdout2, stderr2 = client.exec_command(cmd2)
print("style.css hd-hero rules:")
print(stdout2.read().decode())

client.close()
