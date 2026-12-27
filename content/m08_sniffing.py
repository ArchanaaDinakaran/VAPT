from qb import *
mod("m08")

topic("Sniffing basics")
M(1, "A sniffer is:", ["A tool that captures network traffic for analysis", "A password generator", "A firewall", "A port scanner"], 0,
  "Wireshark, tcpdump and Ettercap are common sniffers.")
X(1, "Match the sniffing type.",
  [("Passive sniffing", "Just listening; works on hubs or shared media"),
   ("Active sniffing", "Injecting traffic (ARP spoofing, MAC flooding) to see traffic on switched networks")],
  "Switches killed easy passive sniffing, so attackers moved to active techniques.")
M(2, "Why is passive sniffing hard to detect?", ["It sends no packets of its own", "It uses encryption", "It runs on the router", "It's very fast"], 0,
  "Detection usually focuses on active techniques like ARP spoofing.")
MS(1, "Which protocols are vulnerable to credential sniffing? (Select all)", ["HTTP", "Telnet", "FTP", "SSH"], [0, 1, 2],
  "SSH, HTTPS and SFTP encrypt credentials.")
M(2, "A SPAN (port mirroring) port on a switch is used for:", ["Legitimately copying traffic to a monitoring device", "Blocking traffic", "Spoofing ARP", "Assigning VLANs"], 0,
  "IDS sensors and network analysts use SPAN ports.")
M(2, "Which command shows the ARP cache on Windows and Linux?", ["arp -a", "ipconfig", "netstat -r", "route print only"], 0,
  "On Linux, 'ip neigh' is the modern alternative.")

topic("ARP poisoning")
M(1, "ARP poisoning (ARP spoofing) works by:",
  ["Sending forged ARP replies so victims map the gateway's IP to the attacker's MAC", "Flooding DNS", "Cracking Wi-Fi", "Changing TCP ports"], 0,
  "Traffic then flows through the attacker: a man-in-the-middle (MITM).")
O(2, "Order an ARP poisoning MITM attack.",
  ["Enable IP forwarding on the attacker machine", "Poison victim: 'gateway IP is at attacker MAC'",
   "Poison gateway: 'victim IP is at attacker MAC'", "Victim and gateway traffic flows through attacker", "Sniff or modify traffic"],
  "Without IP forwarding the victim loses connectivity, which is noisy and causes a DoS.")
T(2, "Type the Linux command to enable IP forwarding (echo into /proc).", ["echo 1 > /proc/sys/net/ipv4/ip_forward", "sysctl -w net.ipv4.ip_forward=1"],
  "Needed so poisoned traffic is passed on rather than dropped.")
T(2, "Type the arpspoof command to tell victim 192.168.1.10 that you are the gateway 192.168.1.1 on interface eth0.",
  ["arpspoof -i eth0 -t 192.168.1.10 192.168.1.1"],
  "Run a second instance with targets reversed for full two-way MITM.")
M(2, "Ettercap is:", ["A suite for MITM attacks including ARP poisoning and sniffing", "A password hash format", "A mobile app scanner", "A vulnerability database"], 0,
  "e.g. ettercap -T -M arp:remote /192.168.1.10// /192.168.1.1//")
M(2, "Bettercap is:", ["A modern, modular framework for MITM, network recon and Wi-Fi/BLE attacks", "An antivirus", "A SQL tool", "An APK signer"], 0,
  "It's the successor many testers use instead of Ettercap.")
OUT(2, "What does this ARP table on the victim suggest?",
"""Interface: 192.168.1.10
  Internet Address   Physical Address
  192.168.1.1        08-00-27-aa-bb-cc
  192.168.1.66       08-00-27-aa-bb-cc""",
  ["The gateway and another host share one MAC: likely ARP poisoning", "Everything is normal", "The gateway is down", "DNS spoofing"], 0,
  "Two IPs resolving to the same MAC (when not expected) is a classic ARP spoofing indicator.")
MS(2, "Which defend against ARP poisoning? (Select all)",
  ["Dynamic ARP Inspection (DAI) on switches", "Static ARP entries for critical hosts", "Tools like arpwatch / XArp for detection", "Disabling HTTPS"], [0, 1, 2],
  "Encryption (HTTPS, SSH) also limits what an attacker can read even if MITM succeeds.")
M(2, "Dynamic ARP Inspection relies on which table to validate ARP packets?", ["DHCP snooping binding table", "CAM table", "Routing table", "DNS cache"], 0,
  "It drops ARP replies that don't match known IP-MAC bindings.")
M(2, "Even with a successful MITM, HTTPS traffic is mostly protected because:", ["It's encrypted and the server certificate is validated", "MITM is impossible", "HTTPS uses UDP", "Browsers ignore MITM"], 0,
  "Attackers try SSL stripping or fake certificates, which HSTS and certificate warnings defend against.")
M(3, "SSL stripping works by:", ["Downgrading the victim's connection to HTTP while the attacker talks HTTPS to the server", "Breaking AES", "Stealing the CA's key", "Deleting certificates"], 0,
  "HSTS (and HSTS preload) prevents browsers from ever using HTTP for the site.")
M(2, "The HSTS header tells the browser to:", ["Only connect to the site over HTTPS for a set period", "Cache passwords", "Disable cookies", "Allow mixed content"], 0,
  "Strict-Transport-Security: max-age=31536000; includeSubDomains")

topic("MAC & DHCP attacks")
M(2, "MAC spoofing means:", ["Changing your network card's MAC address to impersonate another device", "Flooding DNS", "Cracking WPA", "Sniffing passively"], 0,
  "Used to bypass MAC filtering or captive portals.")
T(2, "Type the macchanger command to set a random MAC on eth0.", ["macchanger -r eth0"],
  "Bring the interface down first: ip link set eth0 down.")
M(2, "DHCP starvation attacks:", ["Exhaust the DHCP pool with fake requests so a rogue DHCP server can take over", "Crack DHCP passwords", "Speed up DHCP", "Disable DNS"], 0,
  "DHCP snooping on switches mitigates both starvation and rogue servers.")
M(2, "A rogue DHCP server enables MITM by:", ["Handing victims the attacker's IP as default gateway or DNS server", "Encrypting traffic", "Changing MAC addresses", "Scanning ports"], 0,
  "Clients trust whichever DHCP server answers first.")

topic("Session hijacking")
M(1, "Session hijacking is:", ["Taking over a user's valid session, usually by stealing or predicting the session token", "Brute-forcing passwords", "Scanning ports", "Encrypting traffic"], 0,
  "The attacker becomes the user without needing their password.")
X(2, "Match the session hijacking type.",
  [("Network-level hijacking", "Takes over TCP/UDP sessions (e.g. sequence number prediction)"),
   ("Application-level hijacking", "Steals or abuses web session tokens/cookies")],
  "Most modern hijacking is application level.")
MS(2, "Ways to obtain a victim's session cookie include: (Select all)",
  ["Sniffing it over unencrypted HTTP", "Stealing it via XSS", "Session fixation", "Port scanning the server"], [0, 1, 2],
  "Port scanning reveals services, not session tokens.")
M(2, "Session fixation means:", ["The attacker sets a known session ID for the victim before login, then uses it after", "The session expires", "The server crashes", "Cookies are deleted"], 0,
  "Fix: regenerate the session ID after successful login.")
M(2, "Which cookie flag stops JavaScript from reading the cookie (limiting XSS theft)?", ["HttpOnly", "Secure", "SameSite", "Path"], 0,
  "Secure = only sent over HTTPS. SameSite = limits cross-site sending (CSRF defence).")
X(2, "Match the cookie attribute to its protection.",
  [("HttpOnly", "Not accessible to JavaScript"), ("Secure", "Only sent over HTTPS"), ("SameSite=Strict", "Not sent on cross-site requests"),
   ("Expires/Max-Age", "Limits how long the cookie lives")],
  "Missing flags are standard VAPT findings.")
OUT(2, "Which session-security problems does this response show?",
"""HTTP/1.1 200 OK
Set-Cookie: SESSIONID=12345; Path=/""",
  ["Predictable session ID and missing HttpOnly, Secure and SameSite flags", "Nothing wrong", "Only the path is wrong", "The status code is wrong"], 0,
  "Session IDs must be long and random, and cookies should carry proper flags.")
M(2, "Why must session IDs be long and random?", ["To prevent attackers from guessing or predicting valid sessions", "To save bandwidth", "For SEO", "Because cookies need it"], 0,
  "OWASP recommends at least 64 bits of entropy.")
M(3, "TCP session hijacking at the network level requires the attacker to:", ["Predict or observe TCP sequence numbers to inject valid packets", "Know the user's password", "Have physical access", "Use DNS spoofing only"], 0,
  "Randomised initial sequence numbers make blind prediction very hard today.")
M(2, "After logout, a good application should:", ["Invalidate the session on the server", "Only delete the browser cookie", "Keep the session for convenience", "Redirect to HTTP"], 0,
  "If the server still accepts the old token, a stolen cookie keeps working.")
M(2, "Which tool helps a tester replay and modify a captured session cookie in HTTP requests?", ["Burp Suite", "Nmap", "John the Ripper", "Aircrack-ng"], 0,
  "Burp's Repeater lets you swap cookies to test session handling.")
MS(2, "Session hijacking countermeasures: (Select all)",
  ["HTTPS everywhere with HSTS", "Regenerate session ID on login", "Short idle timeouts", "Putting session IDs in URLs"], [0, 1, 2],
  "Session IDs in URLs leak via logs, Referer headers and shared links.")
M(2, "Ferret/Hamster, and Firesheep (2010), demonstrated:", ["How easily cookies on open Wi-Fi over HTTP can be hijacked", "SQL injection", "Android rooting", "Password cracking"], 0,
  "These tools pushed big sites to adopt HTTPS everywhere.")

topic("DNS spoofing")
M(1, "DNS spoofing (DNS poisoning) means:", ["Making a victim resolve a domain to an attacker-controlled IP", "Deleting DNS records", "Speeding up DNS", "Zone transfer"], 0,
  "Victims then land on fake sites while seeing the real domain name.")
X(2, "Match the DNS attack.",
  [("Local DNS spoofing via MITM", "Attacker on LAN answers DNS queries first"), ("DNS cache poisoning", "Injecting false records into a resolver's cache"),
   ("Hosts file modification", "Malware edits the local hosts file"), ("Rogue DNS via DHCP", "Victims are given an attacker's DNS server")],
  "All lead to wrong name resolution.")
M(2, "The Kaminsky attack (2008) showed DNS resolvers could be poisoned by:", ["Racing forged responses with guessed transaction IDs for many random subdomains", "Brute-forcing passwords", "Stealing certificates", "ARP flooding"], 0,
  "Source port randomisation and DNSSEC are the main defences.")
M(2, "DNSSEC protects against DNS spoofing by:", ["Cryptographically signing DNS records so tampering can be detected", "Encrypting all queries", "Hiding domain names", "Blocking port 53"], 0,
  "DNSSEC gives authenticity/integrity, not confidentiality. DoH/DoT provide confidentiality.")
M(2, "Ettercap's dns_spoof plugin reads fake records from:", ["etter.dns", "/etc/passwd", "hosts.deny", "resolv.bak"], 0,
  "You add entries like 'example.com A 192.168.1.66' and enable the plugin during an ARP MITM.")
M(2, "On Windows, the hosts file is located at:", ["C:\\Windows\\System32\\drivers\\etc\\hosts", "C:\\hosts.txt", "C:\\Users\\hosts", "C:\\Program Files\\dns"], 0,
  "On Linux it's /etc/hosts. Entries there override DNS.")
T(1, "Type the Windows command to clear the DNS resolver cache.", ["ipconfig /flushdns"],
  "Useful when cleaning up after a lab DNS spoofing exercise.")
M(2, "DNS over HTTPS (DoH) helps defend against:", ["On-path observation and tampering of DNS queries", "SQL injection", "Weak passwords", "XSS"], 0,
  "DoH/DoT encrypt DNS traffic between client and resolver.")

topic("Detecting & preventing MITM")
MS(2, "Signs that you may be under MITM attack: (Select all)",
  ["Unexpected certificate warnings", "Duplicate MAC addresses in the ARP table", "Sites suddenly loading over HTTP", "Fast page loads"], [0, 1, 2],
  "Never click through certificate warnings on important sites.")
M(2, "Why do VPNs help on public Wi-Fi?", ["They encrypt traffic to a trusted endpoint, so local sniffers see only ciphertext", "They speed up Wi-Fi", "They block all malware", "They hide your MAC permanently"], 0,
  "Local ARP/DNS tricks become far less useful.")
M(2, "802.1X network access control helps prevent sniffing attacks by:", ["Only allowing authenticated devices onto the network", "Encrypting hard drives", "Blocking HTTPS", "Changing DNS"], 0,
  "Unknown attacker laptops can't simply plug in.")
M(2, "Network segmentation limits sniffing impact because:", ["Attackers can only see traffic in their own segment/VLAN", "It encrypts everything", "It disables ARP", "It removes switches"], 0,
  "Sensitive systems should sit in separate segments.")
M(2, "Which tool is designed to detect ARP spoofing on a LAN?", ["arpwatch", "Hydra", "sqlmap", "apktool"], 0,
  "It logs IP/MAC pairings and alerts on changes.")
M(2, "Promiscuous-mode detection tools (like nmap's sniffer-detect script) try to find:", ["Machines running sniffers", "Open ports", "Weak passwords", "DNS records"], 0,
  "They send specially crafted packets that only promiscuous NICs respond to.")
OUT(2, "What has an attacker captured with Wireshark here?",
"""POST /login.php HTTP/1.1
Host: intranet.local
Content-Type: application/x-www-form-urlencoded

username=priya&password=Welcome%40123""",
  ["Cleartext login credentials (priya / Welcome@123) sent over HTTP", "An encrypted token", "Only the hostname", "A DNS response"], 0,
  "%40 is URL-encoded '@'. Intranet sites must use HTTPS too.")
