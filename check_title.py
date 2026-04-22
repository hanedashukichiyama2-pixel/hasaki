import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect('45.119.83.233', username='root', password='nSmaPGEY39', timeout=15)

cmd = "head -10 /var/www/kiotviet.test9.io.vn/hot_deals.html"
stdin, stdout, stderr = client.exec_command(cmd)
print("hot_deals.html title:")
print(stdout.read().decode())

cmd2 = "wc -l /var/www/kiotviet.test9.io.vn/hot_deals.html"
stdin2, stdout2, stderr2 = client.exec_command(cmd2)
print("hot_deals.html line count:")
print(stdout2.read().decode())

client.close()
