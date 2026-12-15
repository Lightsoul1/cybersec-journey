from scapy.all import sniff, IP, TCP

seen ={}
alerted = set()
def show(pkt):
	if pkt.haslayer(TCP) and pkt[TCP].flags == "S":
		src = pkt[IP].src
		port = pkt[TCP].dport

		if src not in seen:
			seen[src] = set()
		seen[src].add(port)

		if len(seen[src]) >= 10 and src not in alerted:
			print("ALERT: port scan detected from", src)
			alerted.add(src)
print("Watching for port scans on eth1...(Ctrl+C to stop)")

sniff(iface="eth1", prn=show, store=False)
