# 30-Day Cybersecurity Journey 🔐

Hands-on learning log by **Harshit Gupta**: building, breaking and defending systems in my own home lab.

## 📈 Progress
- [x] Week 1 – Lab setup, Python, networking ✅
- [x] Week 2 – Pentesting Metasploitable 2 ✅
- [ ] Week 3 – Web app security (OWASP Top 10)
- [ ] Week 4 – Detection with Wazuh + Python alerting tool

## 📒 Daily log
| Day | Topic | Highlights |
|---|---|---|
| [Day 1](week-1/day-1/day-1.md) | Home lab + reconnaissance | Built an isolated lab; Nmap found 23 open ports, 6 rated critical |
| [Day 2](week-1/day-2/python/password-checker.py) | Python basics | Password strength checker with common-password list and scoring |
| [Day 2](week-1/day-2/python/log-analyzer/log_analyzer.py) | Python for SOC | Log analyser that detects SSH brute-force attempts per IP |
| [Day 2](week-1/day-2/python/port-scanner.py) | Python networking | Built a TCP port scanner with sockets; results matched Nmap exactly |
| [Day 3](week-1/day-3/day-3.md) | Packet analysis | Compared my scanner vs Nmap SYN scan in Wireshark; found Nmap's Win=1024 fingerprint |
| [Day 4](week-1/day-4/python/scan-detector.py) | Network detection | Built a Scapy port-scan detector: alerts once per IP after 10+ different ports, avoiding alert fatigue |
| [Day 5](week-2/day-5/vsftpd-234-backdoor.md) | Exploitation | Rooted Metasploitable via the vsftpd 2.3.4 backdoor (CVE-2011-2523), manually and with Metasploit; full pentest finding |
| [Day 6](week-2/day-6/samba-usermap-injection.md) | Exploitation | Rooted Metasploitable via Samba command injection (CVE-2007-2447); covers the OS command injection bug class |
| [Day 7](week-2/day-7/privilege-escalation-suid-nmap.md) | Privilege escalation | Chained distcc foothold → SUID nmap abuse to escalate daemon → root; full foothold-to-root chain |
| [Day 8](week-2/day-8/weak-credentials-bruteforce.md) | Credential attack | Brute-forced weak default credentials with Hydra; adapted across SSH/Telnet/FTP when tools failed |
| [Week 2 Report](week-2/penetration-test-report.md) | **Capstone** | Full penetration test report: 4 vulnerability classes chained to root, with exec summary, attack narrative & remediation |

## 🧪 Lab
VirtualBox · Kali Linux (attacker) · Metasploitable 2 (target) · isolated host-only network

## 📫 Connect
[LinkedIn](https://www.linkedin.com/in/harshit-gupta-249714324/) · [TryHackMe](https://tryhackme.com/p/harshitharshittt)
