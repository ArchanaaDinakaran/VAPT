from qb import *
mod("m04")

topic("Fundamentals")
M(1, "Social engineering is:",
  ["Manipulating people into revealing information or performing actions that compromise security",
   "Engineering a social media app", "A type of port scan", "A firewall technique"], 0,
  "It exploits human trust, fear, urgency and helpfulness rather than technical flaws.")
X(1, "Match the psychological principle to its social engineering use.",
  [("Authority", "Pretending to be the CEO or police"), ("Urgency", "'Your account will be locked in 1 hour'"),
   ("Scarcity", "'Only 3 free laptops left, claim now'"), ("Social proof", "'Everyone in your team already did this'"),
   ("Liking", "Building friendly rapport before asking")],
  "These come from Cialdini's principles of influence and appear in almost every attack.")
M(1, "Why is social engineering so effective?",
  ["Humans naturally trust, want to help and react to pressure", "Computers cannot stop it so it always works",
   "It needs no planning", "It only targets IT staff"], 0,
  "Technical controls can be bypassed if a person simply hands over access.")
O(2, "Order the social engineering attack life cycle.",
  ["Research the target (information gathering)", "Develop trust / pretext", "Exploit the relationship (ask for info/action)",
   "Exit without raising suspicion"],
  "Attackers research first, then build credibility, then make the request.")
MS(1, "Which are common social engineering attack types? (Select all)",
  ["Phishing", "Baiting with infected USB drives", "Shoulder surfing", "SYN flooding"], [0, 1, 2],
  "SYN flooding is a technical denial-of-service attack.")

topic("Phishing family")
X(1, "Match the phishing variant to its target.",
  [("Spear phishing", "A specific individual or small group"), ("Whaling", "Senior executives (CEO, CFO)"),
   ("Mass phishing", "Large numbers of random users"), ("Clone phishing", "Copy of a real email with malicious link swapped in")],
  "Targeted variants use OSINT to be far more convincing.")
M(2, "Business Email Compromise (BEC) typically involves:",
  ["Impersonating an executive or vendor to trick staff into transferring money", "Encrypting files for ransom",
   "Scanning email servers", "Cracking Wi-Fi"], 0,
  "BEC often uses look-alike domains or a compromised real mailbox.")
OUT(2, "Look at this email header line. What is the red flag?",
"""From: "HDFC Bank Security" <alerts@hdfcbank-secure-verify.co>
Subject: URGENT: KYC expired - account blocked in 2 hours""",
  ["Look-alike domain not belonging to the real bank, plus urgency pressure", "Nothing; it's legitimate",
   "The subject is too short", "Banks never use email"], 0,
  "Check the real domain, not the display name. Urgency is a classic manipulation lever.")
M(2, "Typosquatting is:", ["Registering misspelled domains (e.g. arnazon.com) to fool users", "Typing passwords slowly", "A keylogger technique", "DNS zone transfer"], 0,
  "Look-alike domains are used for phishing and credential harvesting.")
M(2, "Homograph (IDN) attacks use:", ["Characters from other alphabets that look identical (e.g. Cyrillic 'а')", "Very long URLs", "Encrypted emails", "QR codes only"], 0,
  "Browsers show punycode (xn--) for suspicious IDNs to help users.")
M(2, "Quishing refers to:", ["Phishing using QR codes", "Quick phishing", "Phishing over Bluetooth", "Phishing via quizzes only"], 0,
  "QR codes hide the destination URL and are often scanned on less-protected phones.")
M(2, "In an authorised phishing simulation, the main goal is:",
  ["Measure susceptibility and improve awareness, not to shame individuals", "Collect employees' real passwords for later use",
   "Punish employees who click", "Steal money"], 0,
  "Good programs report aggregate metrics (click rate, report rate) and train users.")
M(2, "GoPhish is:", ["An open-source phishing simulation framework", "A password cracker", "An Android scanner", "A packet sniffer"], 0,
  "It manages campaigns, landing pages and tracks clicks/submissions for authorised tests.")
M(2, "The Social-Engineer Toolkit (SET) in Kali can:",
  ["Create credential-harvesting pages and phishing payloads for authorised tests", "Scan ports", "Crack WPA2", "Decompile APKs"], 0,
  "SET's 'Website Attack Vectors' > 'Credential Harvester' clones a login page.")
MS(2, "Which are signs of a phishing email? (Select all)",
  ["Sender domain doesn't match the organisation", "Urgent threat or reward", "Links whose real URL differs from the shown text",
   "Email sent during business hours"], [0, 1, 2],
  "Hover over links before clicking to see the real destination.")
M(1, "What is the single best action for an employee who receives a suspicious email?",
  ["Report it to the security team using the official process", "Reply asking if it's real", "Forward it to all colleagues", "Click to check"], 0,
  "Fast reporting lets the security team block it for everyone.")

topic("Phone, physical & in-person")
M(1, "Vishing is:", ["Voice phishing over phone calls", "Video phishing", "Virus phishing", "VPN hijacking"], 0,
  "Common pretexts: bank fraud team, IT helpdesk, tax department.")
M(2, "An attacker calls the helpdesk pretending to be a travelling manager who forgot their password. This is:",
  ["Pretexting via vishing targeting the helpdesk", "Shoulder surfing", "Dumpster diving", "Baiting"], 0,
  "Helpdesks must verify identity with strong procedures before resetting passwords or MFA.")
M(1, "Shoulder surfing means:", ["Watching someone enter a password or PIN", "Surfing malicious websites", "Tailgating through a door", "Reading emails remotely"], 0,
  "Privacy screens and awareness help prevent it.")
M(1, "Dumpster diving is:", ["Searching trash for useful documents or devices", "Deleting files", "Diving into deep web forums", "Searching a database"], 0,
  "Shred sensitive documents and securely wipe old drives.")
M(1, "Baiting is:", ["Leaving infected media (like USB drives) for victims to find and use", "Sending spam", "Scanning ports", "Encrypting files"], 0,
  "Curiosity makes people plug in found USBs. Disable autorun and train staff.")
M(1, "Tailgating (piggybacking) is:", ["Following an authorised person into a restricted area", "Following someone online", "Sniffing traffic", "Copying a website"], 0,
  "Mantraps and badge-only turnstiles help prevent it.")
M(2, "Quid pro quo social engineering offers:", ["A service or benefit in exchange for information or access", "Nothing in return", "Only threats", "A refund"], 0,
  "Example: 'free IT support' in exchange for the victim running a program.")
M(2, "Impersonation of a delivery person to enter an office is an example of:", ["Physical social engineering with a pretext", "Phishing", "Smishing", "SQL injection"], 0,
  "Physical tests require explicit written authorisation and an authorisation letter on hand.")
M(2, "Reverse social engineering means:",
  ["The attacker creates a problem and positions themselves as the helper so the victim contacts them", "Training users", "Undoing an attack", "Decompiling apps"], 0,
  "The victim initiates contact, so they trust the attacker more.")
M(2, "Eavesdropping in social engineering refers to:", ["Secretly listening to conversations or reading communications", "Brute-forcing", "Hashing", "Port knocking"], 0,
  "Discussing sensitive matters in public places leaks information.")
M(2, "Insider threats are dangerous because insiders:", ["Already have legitimate access and knowledge of systems", "Use more powerful laptops", "Can't be monitored legally", "Only work at night"], 0,
  "Least privilege, monitoring and offboarding processes reduce insider risk.")

topic("Online & identity")
M(2, "Fake social media profiles are used in social engineering to:", ["Build trust and gather information from employees", "Speed up networks", "Patch systems", "Crack hashes"], 0,
  "Attackers pose as recruiters or colleagues on LinkedIn.")
M(2, "Identity theft in the context of social engineering means:", ["Using stolen personal information to impersonate someone", "Changing your own name", "A DNS attack", "A type of encryption"], 0,
  "In India this falls under IT Act Section 66C.")
M(2, "A watering hole attack:", ["Compromises a website the target group frequently visits", "Floods a network", "Phishes via SMS", "Steals Wi-Fi passwords"], 0,
  "Attackers infect a trusted site rather than attacking the target directly.")
M(2, "Pharming differs from phishing because it:", ["Redirects users to fake sites by manipulating DNS or hosts files, even if they type the correct URL", "Uses phone calls", "Uses USB drives", "Targets only executives"], 0,
  "It relates closely to DNS spoofing covered in Unit 2.")
M(2, "Deepfake voice calls impersonating executives are an evolving form of:", ["Vishing / CEO fraud", "SQL injection", "ARP poisoning", "Keylogging"], 0,
  "Verification via a known call-back number defeats this.")
M(2, "MFA fatigue (push bombing) works by:",
  ["Sending repeated MFA push prompts until the tired user approves one", "Cracking OTPs mathematically", "Stealing SIM cards", "Disabling MFA in settings"], 0,
  "Number matching and limits on push attempts mitigate this.")
M(2, "SIM swapping lets an attacker:", ["Take over the victim's phone number to receive SMS OTPs", "Clone a website", "Scan ports", "Read encrypted disks"], 0,
  "It often starts by social engineering the mobile carrier.")

topic("Countermeasures")
MS(1, "Which countermeasures reduce social engineering risk? (Select all)",
  ["Regular security awareness training", "Clear verification procedures for helpdesk and payments",
   "Phishing-resistant MFA (e.g. FIDO2 keys)", "Posting org charts publicly with phone numbers"], [0, 1, 2],
  "Publishing detailed staff info makes attacks easier.")
M(2, "Why is FIDO2/WebAuthn considered phishing-resistant MFA?",
  ["The key is bound to the real website's origin, so it won't authenticate on a fake site", "It uses longer passwords",
   "It sends SMS codes", "It's free"], 0,
  "SMS and OTP codes can be typed into a phishing page and relayed; FIDO2 cannot.")
M(2, "A clean-desk policy helps prevent:", ["Information leaks from papers and notes left on desks", "SQL injection", "Port scans", "DNS spoofing"], 0,
  "Sticky notes with passwords are a classic finding in physical assessments.")
M(2, "Which metric best shows that awareness training is working over time?",
  ["Rising phishing report rate and falling click rate", "Number of emails sent", "Number of firewalls", "Server uptime"], 0,
  "Reporting is as important as not clicking.")
M(1, "To verify a payment change request received by email, staff should:",
  ["Call the requester on a known, previously recorded number", "Reply to the same email", "Call the number in the email signature", "Approve it if it looks urgent"], 0,
  "Out-of-band verification defeats BEC.")
TF(1, "Technical controls alone fully prevent social engineering.", False,
   "People can be persuaded to bypass controls; training and processes are essential.")
M(2, "During an authorised physical test, a guard stops you. You should:",
  ["Stop, show your authorisation letter and ask them to call the emergency contact", "Run away", "Argue", "Force your way in"], 0,
  "Safety first. The letter exists exactly for this situation.")
M(2, "Which data should NEVER be collected during a phishing simulation report?",
  ["Employees' actual typed passwords in readable form", "Click rates", "Department-level stats", "Report rates"], 0,
  "Capture only that a submission happened. Never store real credentials.")
M(2, "Which policy most directly limits damage if an employee is tricked into revealing their password?",
  ["Multi-factor authentication", "Password expiry every 7 days", "Longer email signatures", "Disabling printers"], 0,
  "MFA means a stolen password alone isn't enough.")
