import paramiko

HOST = '45.119.83.233'
USER = 'root'
PASS = 'nSmaPGEY39'

print(f'Connecting to {HOST}...')
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, username=USER, password=PASS, timeout=30)

commands = [
    'rm -rf /var/cache/nginx/*',
    'systemctl restart nginx',
    'echo "Nginx cache cleared and restarted successfully."'
]

for cmd in commands:
    print(f'> {cmd}')
    stdin, stdout, stderr = client.exec_command(cmd)
    
    out = stdout.read().decode().strip()
    err = stderr.read().decode().strip()
    
    if out:
        print(out)
    if err:
        print(f'ERROR: {err}')

client.close()
