time = '1h 45m,360s,25m,30m 120s,2h 60s'
time_list = time.split(',')
time_minutes = 0

for part in time_list:
    for i in part.split():
        if 'h' in i:
            time_minutes += (int(i.replace('h','')) * 60)
        elif 'm' in i:
            time_minutes += int(i.replace('m',''))
        elif 's' in i:
            time_minutes += (int(i.replace('s','')) // 60)

print(time_minutes)