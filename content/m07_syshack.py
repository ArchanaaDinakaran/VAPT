from qb import *
mod("m07")

topic("Password attacks")
X(1, "Match the password attack to its description.",
  [("Dictionary attack", "Tries words from a wordlist"), ("Brute force", "Tries every possible combination"),
   ("Hybrid attack", "Wordlist words plus mutations like 'Password2024!'"), ("Password spraying", "One common password against many accounts"),
   ("Credential stuffing", "Reuses leaked username/password pairs from other breaches")],
  "Spraying avoids account lockouts by trying few passwords per account.")
X(2, "Match the attack mode to where it runs.",
  [("Online attack", "Guesses against a live login service (e.g. Hydra on SSH)"),
   ("Offline attack", "Cracks captured hashes on the attacker's own machine (e.g. Hashcat)")],
  "Offline attacks are far faster and don't trigger lockouts.")
M(2, "Why is password spraying effective against organisations with lockout policies?",
  ["Each account only gets one or two attempts, staying below the lockout threshold", "It disables lockouts", "It cracks hashes offline", "It uses no passwords"], 0,
  "Seasonal passwords like 'Winter2024!' are commonly sprayed.")
M(2, "A rainbow table is:", ["A precomputed table of hashes for fast lookup", "A colourful wordlist", "A firewall table", "A routing table"], 0,
  "Salting defeats rainbow tables because each hash would need its own table.")
M(1, "rockyou.txt is:", ["A famous wordlist of ~14 million real leaked passwords", "A music app", "A Kali theme", "An exploit"], 0,
  "In Kali it's at /usr/share/wordlists/rockyou.txt.gz (gunzip it first).")
M(1, "Hydra is used for:", ["Online brute-force/dictionary attacks on network login services", "Offline hash cracking only", "Packet sniffing", "APK decompiling"], 0,
  "It supports SSH, FTP, HTTP forms, RDP, SMB and many more.")
T(2, "Type the Hydra command to attack SSH on 10.10.10.5 with user 'admin' and wordlist rockyou.txt.",
  ["hydra -l admin -P rockyou.txt ssh://10.10.10.5", "hydra -l admin -P rockyou.txt 10.10.10.5 ssh"],
  "-l single user, -L user list; -p single password, -P password list.", hint="hydra -l ... -P ... ssh://...")
M(2, "In Hydra, the difference between -l and -L is:", ["-l is one username; -L is a file of usernames", "-l is login; -L is logout", "-L is lowercase", "No difference"], 0,
  "Same pattern for -p / -P with passwords.")
M(2, "Medusa and Ncrack are:", ["Alternative online password attack tools similar to Hydra", "Hash identifiers", "Web scanners", "Sniffers"], 0,
  "Ncrack is from the Nmap project.")

topic("Hashes & cracking")
X(2, "Match the hash to its type (by format).",
  [("5f4dcc3b5aa765d61d8327deb882cf99", "MD5 (32 hex chars)"),
   ("$6$saltsalt$...", "SHA-512 crypt (Linux /etc/shadow)"),
   ("$2y$10$...", "bcrypt"),
   ("8846F7EAEE8FB117AD06BDD830B7586C", "NTLM (Windows)")],
  "Identify hashes with hashid or hash-identifier before cracking.")
M(1, "The MD5 hash 5f4dcc3b5aa765d61d8327deb882cf99 is famous because it is the hash of:", ["password", "admin", "123456", "root"], 0,
  "Unsalted common hashes can be looked up instantly. Never use unsalted MD5 for passwords.")
M(1, "John the Ripper and Hashcat are used for:", ["Offline password hash cracking", "Port scanning", "Phishing", "ARP spoofing"], 0,
  "Hashcat is GPU-optimised; John is versatile with many format converters (zip2john, ssh2john...).")
T(2, "Type the John the Ripper command to crack hashes.txt using rockyou.txt.", ["john --wordlist=rockyou.txt hashes.txt", "john hashes.txt --wordlist=rockyou.txt"],
  "Use 'john --show hashes.txt' to display cracked passwords.")
T(2, "Type the John command to display already-cracked passwords from hashes.txt.", ["john --show hashes.txt"],
  "Cracked results are stored in john.pot.")
X(2, "Match the Hashcat mode (-m) to the hash type.",
  [("-m 0", "MD5"), ("-m 100", "SHA1"), ("-m 1000", "NTLM"), ("-m 1800", "sha512crypt ($6$)"), ("-m 3200", "bcrypt")],
  "Choosing the wrong mode is the most common beginner mistake.")
T(2, "Type the Hashcat command to crack MD5 hashes in hashes.txt using rockyou.txt in dictionary mode.",
  ["hashcat -m 0 -a 0 hashes.txt rockyou.txt", "hashcat -a 0 -m 0 hashes.txt rockyou.txt", "hashcat -m 0 hashes.txt rockyou.txt"],
  "-a 0 = straight/dictionary attack. -a 3 = mask (brute force).")
M(2, "In Hashcat, attack mode -a 3 with mask ?d?d?d?d means:", ["Brute-force all 4-digit numbers", "Dictionary attack", "Combinator attack", "Rule-based attack"], 0,
  "?d digit, ?l lowercase, ?u uppercase, ?s special, ?a all.")
M(2, "Hashcat rules (e.g. best64.rule) are used to:", ["Mutate wordlist entries (capitalise, append digits, leetspeak)", "Limit GPU usage", "Identify hashes", "Upload hashes"], 0,
  "Rules massively increase success against human-chosen passwords.")
M(2, "On Linux, password hashes are stored in:", ["/etc/shadow", "/etc/passwd", "/etc/hosts", "/var/log/auth.log"], 0,
  "/etc/passwd is world-readable but holds 'x' placeholders; /etc/shadow is root-only.")
T(2, "Type the command that combines /etc/passwd and /etc/shadow into a format John can crack (output to unshadowed.txt).",
  ["unshadow /etc/passwd /etc/shadow > unshadowed.txt"], "unshadow is part of John the Ripper.")
M(2, "On Windows, local password hashes are stored in the:", ["SAM database", "Registry Run key", "hosts file", "Event log"], 0,
  "Located at C:\\Windows\\System32\\config\\SAM, locked while Windows runs; protected by the SYSTEM key.")
M(2, "Which Windows hash type is NOT salted, making identical passwords produce identical hashes?", ["NTLM", "bcrypt", "sha512crypt", "Argon2"], 0,
  "NTLM is MD4 of the UTF-16LE password, with no salt.")
M(3, "Pass-the-Hash (PtH) attacks work because:", ["NTLM authentication accepts the hash itself, so cracking isn't needed", "Hashes are reversible", "Kerberos is disabled", "SMB is encrypted"], 0,
  "Mitigations include LAPS, disabling NTLM where possible and restricting admin accounts.")
M(2, "Mimikatz is a well-known tool for:", ["Extracting credentials (hashes, tickets, plaintext) from Windows memory (LSASS)", "Port scanning", "Web fuzzing", "Wi-Fi cracking"], 0,
  "Credential Guard and LSA protection help defend against it.")
OUT(2, "You run 'hashid' on a hash. What should you use to crack it?",
"""Analyzing '$2y$10$abcdefghijklmnopqrstuuGu1wKSfp0wP9YQXc8fvY.n3H0aI7Z9X2'
[+] Blowfish(OpenBSD)
[+] bcrypt""",
  ["Hashcat mode 3200 (bcrypt), expecting slow cracking speed", "Hashcat mode 0 (MD5)", "It can't be cracked at all", "Base64 decode it"], 0,
  "bcrypt is deliberately slow; only weak passwords will fall in reasonable time.")
M(2, "Which password is strongest against cracking?", ["A long random passphrase like 'correct-horse-battery-staple-7!'", "P@ssw0rd", "Admin123", "Summer2025!"], 0,
  "Length beats complexity. Common patterns are in every wordlist and rule set.")

topic("Password countermeasures")
MS(2, "Which defences reduce password attack success? (Select all)",
  ["MFA", "Account lockout / rate limiting", "Slow salted hashing (bcrypt/Argon2)", "Storing passwords in plaintext for recovery"], [0, 1, 2],
  "Plaintext storage is a critical finding.")
M(2, "Which policy is recommended by modern guidance (e.g. NIST SP 800-63B)?",
  ["Check passwords against breached lists and favour length; avoid forced frequent rotation", "Force change every 7 days", "Require exactly 8 characters", "Ban spaces"], 0,
  "Frequent forced changes lead to predictable patterns like Password1, Password2.")
M(2, "Default credentials (admin/admin) on devices are dangerous because:", ["They're publicly documented and tried first by attackers", "They're encrypted", "They expire quickly", "They're long"], 0,
  "Always check vendor defaults during testing; change them in hardening.")

topic("Keyloggers")
M(1, "A keylogger is:", ["Software or hardware that records keystrokes", "A tool that encrypts keys", "A key management system", "A port scanner"], 0,
  "Keyloggers capture passwords, messages and card numbers as the user types.")
X(1, "Match the keylogger type.",
  [("Hardware keylogger", "A small device between keyboard and computer"), ("Software keylogger", "Program that hooks keyboard input in the OS"),
   ("Kernel-level keylogger", "Runs as a driver with deep system access, hard to detect"),
   ("Browser/form-grabbing keylogger", "Captures data submitted in web forms")],
  "Hardware keyloggers can't be found by antivirus; physical inspection is needed.")
M(2, "Which defence specifically helps against hardware keyloggers?", ["Physical inspection of keyboard connections and controlled access", "Antivirus scans", "Changing DNS", "Disabling cookies"], 0,
  "Hardware loggers are invisible to software.")
MS(2, "Which reduce the impact of keyloggers? (Select all)",
  ["MFA with a separate device", "Endpoint detection & response (EDR)", "Least privilege so malware can't install drivers", "Typing passwords faster"], [0, 1, 2],
  "A stolen password is less useful when MFA is required.")
M(2, "In a VAPT engagement, Meterpreter's 'keyscan_start' demonstrates:", ["That a compromised host allows keystroke capture, proving post-exploitation impact", "A port scan", "A DNS attack", "Hash cracking"], 0,
  "Use only within the agreed scope; avoid capturing unrelated personal data.")
M(2, "Spyware differs from a simple keylogger because it:", ["Collects broader activity (screenshots, browsing, files) and sends it out", "Only logs keys", "Is always hardware", "Is legal"], 0,
  "Keyloggers are often one component of spyware or RATs.")
M(2, "An on-screen/virtual keyboard defends against:", ["Basic keystroke-logging keyloggers", "All malware", "Phishing", "SQL injection"], 0,
  "Screen-capturing malware can still defeat it.")

topic("Linux privilege escalation")
M(1, "Privilege escalation means:", ["Gaining higher permissions than initially obtained (e.g. user to root)", "Increasing network speed", "Logging in normally", "Patching a system"], 0,
  "Usually follows initial access with a low-privileged shell.")
X(1, "Match the escalation type.",
  [("Vertical escalation", "Low-privilege user gains admin/root"), ("Horizontal escalation", "User accesses another user's account at the same level")],
  "IDOR in web apps is a typical horizontal escalation.")
T(1, "Type the command to see which commands the current Linux user can run with sudo.", ["sudo -l"],
  "Entries like '(ALL) NOPASSWD: /usr/bin/vim' can often be abused (see GTFOBins).")
M(2, "GTFOBins is:", ["A curated list of Unix binaries that can be abused for privesc/shell escapes", "A malware repo", "A CVE scanner", "A wordlist"], 0,
  "Windows equivalent: LOLBAS.")
M(2, "If 'sudo -l' shows (root) NOPASSWD: /usr/bin/find, why is this dangerous?", ["find can execute commands (-exec) as root, e.g. spawning a root shell", "find deletes files", "It isn't dangerous", "find only lists files"], 0,
  "Any binary that can run commands or edit files becomes a root path when allowed via sudo.")
T(2, "Type the find command to list SUID binaries on Linux (suppress errors).", ["find / -perm -4000 2>/dev/null", "find / -perm -u=s -type f 2>/dev/null", "find / -perm -4000 -type f 2>/dev/null", "find / -type f -perm -4000 2>/dev/null"],
  "SUID binaries run with the owner's (often root's) privileges.")
M(2, "What does the SUID bit do?", ["The file runs with the privileges of its owner, not the user running it", "Makes the file hidden", "Encrypts the file", "Deletes it after running"], 0,
  "/usr/bin/passwd is SUID root legitimately. Unusual SUID binaries are privesc gold.")
M(2, "A root cron job runs a script that is world-writable. The risk is:", ["Any user can add commands that will run as root", "Nothing", "The cron daemon crashes", "It only affects logs"], 0,
  "Check /etc/crontab and scripts it calls for weak permissions.")
M(2, "Kernel exploits for privesc (e.g. Dirty COW, Dirty Pipe) are:", ["Exploits of bugs in the Linux kernel itself, fixed by kernel updates", "Web exploits", "Password attacks", "Always safe to run"], 0,
  "Kernel exploits can crash systems; use carefully and with permission.")
T(2, "Type the command to show the Linux kernel version.", ["uname -a", "uname -r"],
  "Compare the version against known kernel CVEs.")
M(2, "LinPEAS is:", ["An automated Linux privilege escalation enumeration script", "A wordlist", "A scanner for Windows", "A mobile testing tool"], 0,
  "It highlights SUID files, sudo rights, cron jobs, writable paths, credentials and more. WinPEAS is the Windows version.")
M(2, "Linux 'capabilities' like cap_setuid on a binary (e.g. python3) can allow:", ["Changing UID to 0 and getting a root shell", "Faster execution only", "Network access", "Nothing"], 0,
  "List with: getcap -r / 2>/dev/null")
M(2, "Finding a password in a world-readable config file (e.g. /var/www/html/config.php) helps privesc because:", ["Admins often reuse passwords for other accounts like root or the DB", "It encrypts the shell", "It patches the kernel", "It's unrelated"], 0,
  "Credential reuse is one of the most common real-world escalation paths.")
M(3, "A PATH hijacking attack works when:", ["A privileged program calls a command without its full path and the attacker controls an earlier PATH directory", "The PATH is encrypted", "PATH is empty", "Using absolute paths"], 0,
  "Fix: privileged scripts should use absolute paths like /usr/bin/tar.")
M(2, "Members of the 'docker' group on Linux can typically:", ["Gain root by mounting the host filesystem in a container", "Only view logs", "Nothing special", "Change their password only"], 0,
  "Docker group membership is effectively root.")

topic("Windows privilege escalation")
T(1, "Type the Windows command to show the current user's privileges.", ["whoami /priv"],
  "Privileges like SeImpersonatePrivilege can lead to SYSTEM via 'potato' attacks.")
M(2, "SeImpersonatePrivilege is commonly abused via:", ["Potato-family exploits to obtain SYSTEM", "SQL injection", "Phishing", "ARP spoofing"], 0,
  "Service accounts (IIS, MSSQL) often have this privilege.")
M(2, "An 'unquoted service path' vulnerability exists when:", ["A service path with spaces isn't quoted, letting Windows run an attacker's executable earlier in the path", "A service has no name", "A service runs as a user", "Quotes are used"], 0,
  "e.g. C:\\Program Files\\My App\\svc.exe may try C:\\Program.exe first.")
M(2, "Weak service permissions let a low-privilege user:", ["Change the service binary path to their own program running as SYSTEM", "Read email", "Scan ports", "Patch the OS"], 0,
  "Check with accesschk or WinPEAS.")
M(2, "AlwaysInstallElevated set in the registry means:", ["Any user can install MSI packages with SYSTEM privileges", "Updates install automatically", "UAC is stronger", "Only admins can install"], 0,
  "Both HKLM and HKCU keys must be set to 1 for it to be exploitable.")
T(2, "Type the Windows command to list installed hotfixes/patches.", ["wmic qfe list", "wmic qfe", "systeminfo", "wmic qfe get hotfixid"],
  "Missing patches point to possible kernel or local privilege escalation exploits.")
M(2, "UAC (User Account Control) bypass refers to:", ["Elevating from a medium-integrity admin process to high integrity without the prompt", "Cracking a password", "Disabling the firewall", "Phishing"], 0,
  "UAC is not a strict security boundary per Microsoft, but bypasses are still reported.")
M(2, "Stored credentials found with 'cmdkey /list' can be abused via:", ["runas /savecred to run commands as that user", "ping", "ipconfig", "netstat"], 0,
  "Saved credentials are a quick escalation path.")
M(2, "Which defence most broadly limits privilege escalation?", ["Least privilege, patching and removing unnecessary admin rights", "More antivirus pop-ups", "Longer usernames", "Disabling logs"], 0,
  "Hardening baselines (CIS Benchmarks) cover most common escalation paths.")
O(2, "Order a typical privilege escalation approach.",
  ["Gain initial low-privilege shell", "Enumerate system (users, sudo, SUID, services, patches)", "Identify a misconfiguration or vulnerable component",
   "Exploit it carefully", "Verify elevated access (whoami / id)", "Document evidence"],
  "Enumeration is 80% of privilege escalation.")
OUT(2, "You run 'id' after an exploit. What happened?",
"""uid=0(root) gid=0(root) groups=0(root)""",
  ["You have root privileges: escalation succeeded", "You're a normal user", "The command failed", "You're in the docker group only"], 0,
  "uid=0 is root on Linux. Screenshot this as evidence.")
OUT(2, "Which finding from this LinPEAS excerpt is the most direct path to root?",
"""[+] Checking 'sudo -l'
User www-data may run the following commands:
    (root) NOPASSWD: /usr/bin/vim
[+] SUID: /usr/bin/passwd /usr/bin/su /usr/bin/mount""",
  ["www-data can run vim as root without a password (vim can spawn a shell)", "passwd is SUID", "mount is SUID", "Nothing exploitable"], 0,
  "passwd/su/mount are normal SUID binaries. The sudo vim rule is the misconfiguration.")
