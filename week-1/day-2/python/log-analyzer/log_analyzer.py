def is_failed_login(line):
    return "Failed password" in line

failed=0
counts={}
with open("auth.log") as f:
    for line in f:
        if is_failed_login(line):
            failed = failed+1
            words = line.split()
            ip = words[-4]
            counts[ip] = counts.get(ip,0) + 1
            print("Failed login from:", ip)

print ("Total Failed logins:", failed)

for ip in counts:
    if counts[ip] >= 3:
        print("ALERT! Possible Brute Force from:", ip)
