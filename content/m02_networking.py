from qb import *
import random
mod("m02")
rng = random.Random(2)

topic("Ports & services")
PORTS = [
 (20, "FTP data", "TCP"), (21, "FTP control", "TCP"), (22, "SSH", "TCP"), (23, "Telnet", "TCP"),
 (25, "SMTP", "TCP"), (53, "DNS", "TCP/UDP"), (67, "DHCP server", "UDP"), (69, "TFTP", "UDP"),
 (80, "HTTP", "TCP"), (88, "Kerberos", "TCP/UDP"), (110, "POP3", "TCP"), (111, "RPCbind / portmapper", "TCP/UDP"),
 (123, "NTP", "UDP"), (135, "Microsoft RPC (MSRPC)", "TCP"), (137, "NetBIOS Name Service", "UDP"),
 (139, "NetBIOS Session (SMB over NetBIOS)", "TCP"), (143, "IMAP", "TCP"), (161, "SNMP", "UDP"),
 (389, "LDAP", "TCP"), (443, "HTTPS", "TCP"), (445, "SMB", "TCP"), (465, "SMTPS", "TCP"),
 (514, "Syslog", "UDP"), (587, "SMTP submission", "TCP"), (636, "LDAPS", "TCP"), (873, "rsync", "TCP"),
 (993, "IMAPS", "TCP"), (995, "POP3S", "TCP"), (1433, "Microsoft SQL Server", "TCP"),
 (1521, "Oracle Database listener", "TCP"), (2049, "NFS", "TCP/UDP"), (3306, "MySQL / MariaDB", "TCP"),
 (3389, "RDP (Remote Desktop)", "TCP"), (5432, "PostgreSQL", "TCP"), (5900, "VNC", "TCP"),
 (5985, "WinRM (HTTP)", "TCP"), (6379, "Redis", "TCP"), (8080, "HTTP alternate / proxy", "TCP"),
 (9200, "Elasticsearch", "TCP"), (27017, "MongoDB", "TCP"),
]
RISK = {
 21: "FTP sends credentials in cleartext and may allow anonymous login.",
 23: "Telnet sends everything, including passwords, in cleartext. Replace with SSH.",
 445: "SMB has a long history of critical bugs (e.g. EternalBlue, MS17-010) and is a key lateral-movement target.",
 3389: "RDP exposed to the internet is a top ransomware entry point (brute force, BlueKeep CVE-2019-0708).",
 6379: "Redis often runs without authentication by default in older setups, allowing data theft or code execution.",
 27017: "Unauthenticated MongoDB instances have caused many large data leaks.",
 9200: "Open Elasticsearch clusters frequently leak entire databases.",
 161: "SNMP with default community strings like 'public' can leak device configuration.",
 2049: "Misconfigured NFS exports can let anyone mount and read/write files.",
 5900: "VNC is often deployed with weak or no passwords.",
}
names = [p[1] for p in PORTS]
for port, name, proto in PORTS:
    base = lambda x: x.split(" ")[0].split("/")[0].rstrip("S").upper()
    cands = [n for n in names if n != name and base(n) != base(name) and base(n) not in base(name) and base(name) not in base(n)]
    distract = rng.sample(cands, 3)
    opts = [name] + distract
    rng.shuffle(opts)
    d = 1 if port in (21, 22, 23, 25, 53, 80, 443, 3389, 445, 3306) else 2
    extra = " " + RISK[port] if port in RISK else ""
    M(d, f"Which service runs by default on port {port}/{proto}?", opts, opts.index(name),
      f"Port {port} ({proto}) = {name}.{extra}")
# reverse direction: type the port
for port, name, proto in PORTS:
    if port in (22, 23, 25, 53, 80, 443, 445, 3389, 3306, 1433, 5432, 161, 389, 88, 21, 110, 143, 6379, 27017, 5985):
        T(1 if port in (22, 80, 443, 21) else 2, f"Type the default port number for {name}.", [str(port)],
          f"{name} uses {port}/{proto} by default. Services can run on non-standard ports, so always confirm with service/version detection.",
          hint=f"Protocol: {proto}")
X(1, "Match the cleartext protocol to its secure replacement.",
  [("Telnet", "SSH"), ("HTTP", "HTTPS"), ("FTP", "SFTP / FTPS"), ("LDAP", "LDAPS")],
  "Cleartext protocols expose credentials to anyone sniffing the network.")
MS(1, "Which protocols send credentials in cleartext by default? (Select all)",
  ["Telnet", "FTP", "HTTP Basic auth over HTTP", "SSH"], [0, 1, 2],
  "SSH encrypts the whole session. HTTP Basic auth is only Base64-encoded, not encrypted, unless used over HTTPS.")
M(2, "Ports 0-1023 are called:",
  ["Well-known (system) ports", "Dynamic ports", "Registered ports only for games", "Private IP ports"], 0,
  "1024-49151 are registered ports; 49152-65535 are dynamic/ephemeral.")
M(1, "How many TCP ports exist per IP address?",
  ["65,535 (1-65535)", "1,024", "255", "100,000"], 0,
  "Port numbers are 16-bit. Nmap scans only the top 1,000 by default unless told -p- for all.")

topic("OSI & TCP/IP")
O(1, "Order the OSI layers from Layer 1 to Layer 7.",
  ["Physical", "Data Link", "Network", "Transport", "Session", "Presentation", "Application"],
  "Mnemonic (bottom-up): Please Do Not Throw Sausage Pizza Away.")
X(1, "Match each item to its OSI layer.",
  [("IP address / routing", "Layer 3 Network"), ("MAC address / switch", "Layer 2 Data Link"),
   ("TCP/UDP ports", "Layer 4 Transport"), ("HTTP / DNS", "Layer 7 Application")],
  "Knowing layers helps you reason about where an attack or a firewall operates.")
M(2, "ARP spoofing attacks operate at which OSI layer?",
  ["Layer 2 (Data Link)", "Layer 3 (Network)", "Layer 4 (Transport)", "Layer 7 (Application)"], 0,
  "ARP maps IP to MAC addresses inside a local network (Layer 2/3 boundary, typically classed as Layer 2).")
O(1, "Order the TCP three-way handshake.", ["SYN", "SYN-ACK", "ACK"],
  "Client sends SYN, server replies SYN-ACK, client confirms with ACK. Nmap's SYN scan abuses this by never sending the final ACK.")
M(1, "What is the key difference between TCP and UDP?",
  ["TCP is connection-oriented and reliable; UDP is connectionless with no delivery guarantee",
   "UDP is encrypted; TCP is not", "TCP is only for DNS", "UDP uses the three-way handshake"], 0,
  "UDP is faster but unreliable. UDP scanning is slower and less certain because closed ports may not reply.")
X(2, "Match the TCP flag to its purpose.",
  [("SYN", "Start a connection"), ("ACK", "Acknowledge received data"), ("FIN", "Gracefully close a connection"),
   ("RST", "Abruptly reset/refuse a connection"), ("PSH", "Push data to the application immediately")],
  "Scan types like FIN, NULL and Xmas craft unusual flag combinations to probe firewalls.")
M(2, "A server replies to your SYN with a RST/ACK. The port is most likely:",
  ["Closed", "Open", "Filtered", "Encrypted"], 0,
  "Open = SYN/ACK. Closed = RST. No reply / ICMP unreachable = filtered.")
M(2, "You send SYN packets and get no response at all. Nmap will usually label the port:",
  ["filtered", "open", "closed", "unfiltered"], 0,
  "Silence usually means a firewall dropped the packet.")
M(1, "Which protocol does 'ping' use?", ["ICMP", "TCP", "UDP", "ARP"], 0,
  "Ping uses ICMP Echo Request (type 8) and Echo Reply (type 0). Many firewalls block it, so 'no ping' doesn't mean 'host down'.")
M(2, "Which ICMP type is an Echo Request?", ["Type 8", "Type 0", "Type 3", "Type 11"], 0,
  "Type 0 = Echo Reply, Type 3 = Destination Unreachable, Type 11 = Time Exceeded (used by traceroute).")
M(2, "Traceroute discovers network hops by manipulating which IP header field?",
  ["TTL (Time To Live)", "Source port", "Checksum", "Window size"], 0,
  "Each router decrements TTL; when it hits zero the router sends back ICMP Time Exceeded, revealing itself.")
M(3, "A host replies with TTL=128 to your ping. The OS is most likely:",
  ["Windows", "Linux", "Cisco IOS", "Cannot be guessed at all"], 0,
  "Typical default initial TTLs: Windows 128, Linux/Unix 64, many network devices 255. It's a hint, not proof.")
M(1, "DNS normally uses which port?", ["53", "25", "110", "8080"], 0,
  "UDP 53 for most queries; TCP 53 for zone transfers and large responses.")
M(2, "Zone transfers (AXFR) in DNS use:", ["TCP port 53", "UDP port 53 only", "TCP 25", "UDP 69"], 0,
  "AXFR uses TCP because the response can be large.")

topic("IP addressing")
MS(1, "Which are private (RFC 1918) IPv4 ranges? (Select all)",
  ["10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "8.8.8.0/24"], [0, 1, 2],
  "Private ranges aren't routable on the internet. 8.8.8.8 is Google's public DNS.")
M(1, "127.0.0.1 refers to:", ["The local machine (loopback)", "The default gateway", "A public DNS server", "The broadcast address"], 0,
  "Services bound only to 127.0.0.1 can't be reached from the network, a useful fact during SSRF and privilege escalation.")
M(2, "How many usable host addresses are in a /24 network?", ["254", "256", "255", "128"], 0,
  "2^8 = 256 addresses minus network and broadcast = 254 usable.")
T(2, "How many usable hosts are in a /28 subnet? (number)", ["14"],
  "/28 leaves 4 host bits: 2^4 = 16 addresses minus 2 = 14 usable.", hint="2^(32-28) - 2")
T(2, "What is the subnet mask for a /24 network in dotted decimal?", ["255.255.255.0"],
  "24 ones followed by 8 zeros = 255.255.255.0.")
M(2, "Which address is the broadcast address of 192.168.1.0/24?", ["192.168.1.255", "192.168.1.0", "192.168.1.1", "192.168.255.255"], 0,
  "The broadcast is the last address in the range.")
M(2, "169.254.x.x addresses indicate:",
  ["APIPA / link-local: the host failed to get an address from DHCP", "A public cloud IP",
   "A loopback address", "A multicast group"], 0,
  "In cloud environments, 169.254.169.254 is also the instance metadata service, a famous SSRF target.")
M(1, "What does NAT do?",
  ["Translates private internal addresses to a public address", "Encrypts traffic", "Resolves domain names", "Assigns MAC addresses"], 0,
  "NAT is why many internal hosts share one public IP.")
M(2, "An IPv6 address is how many bits long?", ["128", "32", "64", "256"], 0,
  "IPv6 is often forgotten in scans and firewall rules, creating blind spots.")

topic("Core protocols")
M(1, "What does DHCP do?", ["Automatically assigns IP configuration to hosts", "Resolves names to IPs", "Encrypts web traffic", "Transfers files"], 0,
  "A rogue DHCP server can hand out a malicious gateway/DNS to enable man-in-the-middle attacks.")
M(1, "What does DNS do?", ["Translates domain names to IP addresses", "Assigns IP addresses", "Routes packets between networks", "Sends email"], 0,
  "DNS is also a goldmine for reconnaissance (subdomains, mail servers, verification records).")
M(1, "What does ARP do?", ["Maps an IP address to a MAC address on the local network", "Maps domain names to IPs", "Encrypts Wi-Fi", "Assigns ports"], 0,
  "ARP has no authentication, which is why ARP spoofing works.")
M(2, "Why is ARP spoofing possible?",
  ["ARP has no authentication; hosts accept unsolicited replies", "ARP uses weak encryption",
   "ARP runs over TCP", "Switches forward all traffic to everyone"], 0,
  "An attacker can claim to be the gateway and intercept traffic. Defences: Dynamic ARP Inspection, static entries.")
X(2, "Match the HTTP method to its typical purpose.",
  [("GET", "Retrieve a resource"), ("POST", "Submit data to create/process"),
   ("PUT", "Upload/replace a resource"), ("DELETE", "Remove a resource"), ("OPTIONS", "Ask which methods are allowed")],
  "Unexpectedly enabled PUT/DELETE on a web server can allow file upload or deletion.")
X(1, "Match the HTTP status code to its meaning.",
  [("200", "OK"), ("301", "Moved Permanently (redirect)"), ("403", "Forbidden"),
   ("404", "Not Found"), ("500", "Internal Server Error")],
  "During directory brute-forcing, 403 can still reveal that a path exists.")
M(2, "During content discovery a path returns 403 instead of 404. This suggests:",
  ["The resource likely exists but access is denied", "The resource definitely does not exist",
   "The server is down", "You are already authenticated"], 0,
  "A 403 is worth noting; sometimes access controls can be bypassed.")
M(2, "HTTP status 401 means:", ["Authentication is required or failed", "Access is forbidden even when authenticated", "Resource moved", "Too many requests"], 0,
  "401 = who are you? 403 = I know who you are, and no.")
M(2, "HTTP status 429 means:", ["Too Many Requests (rate limited)", "Not Found", "Server error", "Payload too large"], 0,
  "Rate limiting is a defence against brute force; its absence is often a finding.")
M(1, "HTTP is a ___ protocol, meaning each request is independent.", ["stateless", "stateful", "encrypted", "connectionless UDP"], 0,
  "Cookies and session tokens add state on top of HTTP, which is why session management bugs exist.")
M(2, "Which HTTP header carries session cookies from the browser to the server?", ["Cookie", "Set-Cookie", "Host", "Referer"], 0,
  "The server sets them with Set-Cookie; the browser sends them back in Cookie.")
M(2, "SMTP is used for:", ["Sending email between servers", "Downloading email to a client", "Resolving domains", "Remote desktop"], 0,
  "POP3/IMAP retrieve mail. Open SMTP relays and the VRFY command can be abused.")
M(2, "SNMP 'community strings' act as:", ["Passwords for SNMP access", "Email addresses", "Encryption keys for HTTPS", "Usernames for SSH"], 0,
  "Default strings 'public' (read) and 'private' (write) are a classic finding. SNMPv3 adds real authentication.")
M(2, "Which SNMP version adds proper authentication and encryption?", ["SNMPv3", "SNMPv1", "SNMPv2c", "SNMPv0"], 0,
  "v1 and v2c send community strings in cleartext.")
M(2, "SMB is mainly used for:", ["File and printer sharing in Windows networks", "Sending email", "Web browsing", "Time synchronisation"], 0,
  "SMB enumeration reveals shares, users and OS details; SMBv1 should be disabled.")
M(2, "Kerberos is:", ["The default authentication protocol in Active Directory", "A web server", "A port scanner", "A wireless protocol"], 0,
  "Kerberos uses tickets (TGT, TGS) issued by the KDC on the domain controller, port 88.")
M(2, "LDAP is used to:", ["Query and modify directory services such as Active Directory", "Transfer files", "Stream video", "Send SMS"], 0,
  "Anonymous LDAP binds can leak users, groups and policies.")
M(2, "NTP is important for security because:", ["Accurate time is needed for logs and Kerberos authentication", "It encrypts files", "It blocks malware", "It assigns IPs"], 0,
  "Kerberos fails if clocks differ by more than 5 minutes by default.")

topic("Packet analysis")
M(1, "Wireshark is used to:", ["Capture and analyse network packets", "Crack passwords", "Scan for open ports", "Exploit web apps"], 0,
  "It decodes hundreds of protocols and is essential for understanding traffic.")
X(2, "Match the Wireshark display filter to what it shows.",
  [("http", "HTTP traffic only"), ("ip.addr == 10.0.0.5", "Packets to or from 10.0.0.5"),
   ("tcp.port == 22", "TCP traffic on port 22"), ("dns", "DNS queries and responses")],
  "Display filters narrow down large captures quickly.")
T(2, "Type the Wireshark display filter to show only packets to or from IP 192.168.1.10.",
  ["ip.addr == 192.168.1.10", "ip.addr==192.168.1.10"],
  "ip.addr matches source OR destination. Use ip.src / ip.dst for one direction.", hint="ip.addr ...")
T(3, "Type the Wireshark filter that shows only TCP packets with the SYN flag set and ACK not set.",
  ["tcp.flags.syn == 1 && tcp.flags.ack == 0", "tcp.flags.syn==1 && tcp.flags.ack==0",
   "tcp.flags.syn == 1 and tcp.flags.ack == 0", "tcp.flags.syn==1 and tcp.flags.ack==0"],
  "This isolates connection attempts, useful for spotting port scans.", hint="tcp.flags.syn ... && tcp.flags.ack ...")
M(2, "In a capture you see many SYN packets from one IP to many ports on one host, with few completed handshakes. This indicates:",
  ["A port scan", "Normal web browsing", "A DNS lookup", "A file download"], 0,
  "SYN scans send SYN and reset instead of completing the handshake.")
M(2, "Wireshark 'Follow TCP Stream' helps you:", ["Reconstruct the full conversation of a TCP session", "Block a connection", "Crack TLS", "Change packet contents"], 0,
  "On cleartext protocols (HTTP, FTP, Telnet) this reveals credentials directly.")
M(2, "tcpdump is:", ["A command-line packet capture tool", "A web vulnerability scanner", "A password cracker", "A DNS server"], 0,
  "e.g. tcpdump -i eth0 port 80 -w out.pcap captures HTTP traffic to a file for Wireshark.")
OUT(2, "Read this captured FTP traffic. What did the attacker obtain?",
"""220 (vsFTPd 3.0.3)
USER backup
331 Please specify the password.
PASS Winter2024!
230 Login successful.""",
  ["The FTP username 'backup' and password 'Winter2024!'", "Only the server version", "An encrypted token", "Nothing useful"], 0,
  "FTP sends USER and PASS in cleartext. The 230 response confirms the credentials are valid.")
M(2, "Promiscuous mode on a network card means it:", ["Accepts all frames it sees, not just those addressed to it", "Encrypts all traffic", "Blocks broadcast traffic", "Uses only IPv6"], 0,
  "Needed for sniffing. On switched networks you still only see your own traffic plus broadcasts unless you MITM.")
M(2, "A switch, unlike a hub:", ["Forwards frames only to the destination port based on MAC address", "Broadcasts every frame to all ports", "Works at Layer 7", "Assigns IP addresses"], 0,
  "That's why attackers use ARP spoofing or MAC flooding on switched networks.")
M(3, "MAC flooding attacks a switch by:",
  ["Filling its CAM table so it fails open and broadcasts frames like a hub", "Changing its IP address",
   "Brute-forcing its admin password", "Sending DNS queries"], 0,
  "Port security (limiting MACs per port) mitigates this.")
M(2, "VLAN hopping lets an attacker:", ["Reach traffic on a VLAN they shouldn't have access to", "Speed up the network", "Crack WPA2", "Hide their MAC address permanently"], 0,
  "Techniques include switch spoofing (DTP) and double tagging. Disable DTP on access ports.")
M(2, "A firewall that tracks connection state and allows return traffic automatically is called:", ["Stateful firewall", "Stateless packet filter", "Proxy server", "Hub"], 0,
  "Stateless filters judge each packet alone, which makes some scan tricks (like ACK scans) more informative.")
M(2, "An IDS differs from an IPS because an IDS:", ["Detects and alerts but does not block", "Blocks traffic inline", "Encrypts traffic", "Assigns IPs"], 0,
  "IPS sits inline and can drop malicious traffic.")
M(2, "A reverse proxy or WAF in front of a web app can cause scans to:", ["Show misleading results, such as all ports open or blocked payloads", "Run faster", "Reveal source code", "Bypass authentication"], 0,
  "Identify WAFs early (e.g. with wafw00f) to interpret results correctly.")
