def log_message(first, *detail):
    print(f'[{first}] : ', *detail)

log_message('info', 'user log-in', 'ip = 172.xxx.x.x')
log_message('error', 'no database found', 'check record')