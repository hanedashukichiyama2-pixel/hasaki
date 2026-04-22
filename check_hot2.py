import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect('45.119.83.233', username='root', password='nSmaPGEY39', timeout=15)

# Check what's between <main> and first section
cmd = "sed -n '/<main/,/<section/p' /var/www/kiotviet.test9.io.vn/hot_deals.html | head -40"
stdin, stdout, stderr = client.exec_command(cmd)
print("hot_deals.html main content start:")
print(stdout.read().decode()[:1000])

client.close()
