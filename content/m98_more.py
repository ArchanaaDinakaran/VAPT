from qb import *

mod("m04"); topic("Scenarios")
TF(1, "Legitimate banks and IT teams may ask you to share your OTP over the phone for verification.", False,
   "OTPs must never be shared. Any request for one is a red flag.")
M(2, "Which OSINT source most helps an attacker craft a convincing spear-phishing email to an HR manager?", ["The manager's LinkedIn posts and the company's job openings", "The company's DNS MX record only", "Nmap scan results", "CVE database"], 0,
  "Personal and role context makes pretexts believable, e.g. a fake 'resume' attachment.")
M(2, "Which attachment type is a frequent malware vector in phishing and should be blocked or sandboxed?", ["Office files with macros, ISO/LNK files and password-protected ZIPs", "Plain .txt files", "PNG images only", "Calendar invites never"], 0,
  "Microsoft now blocks internet macros by default, so attackers shifted to ISO/LNK/OneNote.")
M(2, "Pretexting most closely relies on:", ["A fabricated but plausible story and role", "Malware", "Packet crafting", "Encryption"], 0,
  "The pretext gives the attacker a reason to ask.")
M(2, "Which document lists what social engineering activities a tester may perform?", ["The signed Rules of Engagement / scope", "The final report", "The CVE list", "The NDA only"], 0,
  "Social engineering often needs HR/legal sign-off as well.")
X(2, "Match the scenario to the influence principle.",
  [("'This offer expires at midnight'", "Urgency/Scarcity"), ("'I'm calling from the CEO's office'", "Authority"),
   ("'I helped you last week, can you help me now?'", "Reciprocity"), ("'Your whole team has already completed this form'", "Social proof")],
  "Recognising the lever is the first step to resisting it.")
M(2, "A smishing SMS says 'Your electricity will be disconnected tonight, call 98XXXXXXXX'. The attack's goal is usually:", ["Get the victim to call and then install a remote-access app or pay", "Test SMS delivery", "Patch the phone", "Update the meter"], 0,
  "A very common fraud pattern in India.")
M(2, "Remote-access apps (AnyDesk, TeamViewer) are abused in social engineering because:", ["Victims are persuaded to install them, giving attackers full control of the device", "They are malware by design", "They crack passwords", "They disable MFA"], 0,
  "Legitimate tools become dangerous when the person on the other side is an attacker.")

mod("m06"); topic("More")
M(2, "Which Nessus scan policy would you choose for a quick check of a PCI-scope network for missing patches?", ["Credentialed patch audit scan", "Host discovery only", "Web app crawl only", "Malware scan only"], 0,
  "Credentials reveal installed patches precisely.")
M(2, "Why compare scan results over time (trend reports)?", ["To show whether vulnerability counts and mean time to remediate are improving", "To make reports longer", "Scanners require it", "To change CVSS"], 0,
  "Metrics like MTTR show the program's maturity.")
M(2, "A vulnerability in a product that has reached End-of-Life (e.g. Windows Server 2012) means:", ["No more security patches; the system should be upgraded or isolated", "It's automatically safe", "Patches come monthly", "It's a false positive"], 0,
  "EOL software is a common high-risk finding.")
M(2, "OWASP Dependency-Check / Trivy / Snyk are used to:", ["Find known-vulnerable third-party libraries and container packages", "Crack passwords", "Scan Wi-Fi", "Spoof DNS"], 0,
  "Software composition analysis (SCA) covers supply-chain risk.")
M(2, "A finding's 'Steps to Reproduce' section should be detailed enough that:", ["A developer can reproduce the issue independently", "Only the tester understands it", "Attackers can't", "It fits one line"], 0,
  "Include requests, payloads, screenshots and the exact URL.")
M(2, "Which is the best mitigation strategy for 'Outdated Apache 2.4.49 vulnerable to path traversal (CVE-2021-41773)'?", ["Upgrade Apache to the latest patched version and verify the fix", "Rename the server", "Hide the banner only", "Block ping"], 0,
  "Hiding the banner doesn't remove the vulnerability.")
M(2, "Which vulnerability scanner type runs inside the CI/CD pipeline before deployment?", ["SAST/DAST/SCA scanners integrated into DevSecOps", "Network ping sweep", "Wi-Fi scanner", "Physical audit"], 0,
  "Shift-left: find issues before they reach production.")
X(2, "Match the testing type.",
  [("SAST", "Analyses source code without running it"), ("DAST", "Tests the running application from outside"),
   ("SCA", "Checks third-party components for known vulns"), ("IAST", "Instruments the running app to observe behaviour from inside")],
  "Mature programs combine them with manual pentests.")

mod("m08"); topic("More")
M(2, "Why is sniffing on a modern switched network without MITM mostly limited?", ["The switch only forwards frames meant for your port, plus broadcasts", "Switches encrypt traffic", "Sniffers don't work on Ethernet", "Switches block ARP"], 0,
  "Hence active techniques are required.")
M(2, "Which Bettercap module performs ARP spoofing?", ["arp.spoof", "net.probe only", "wifi.deauth", "http.server"], 0,
  "e.g. set arp.spoof.targets 192.168.1.10; arp.spoof on")
M(2, "After a lab ARP-spoofing exercise, good practice is to:", ["Stop the attack cleanly so the tool re-ARPs the correct MACs and verify victims' connectivity", "Leave it running", "Reboot the router", "Delete logs"], 0,
  "Ending abruptly can leave poisoned caches and break connectivity.")
M(2, "LLMNR/NBT-NS poisoning (Responder) works because Windows:", ["Falls back to broadcast name resolution when DNS fails, trusting any responder", "Uses HTTPS for names", "Encrypts NTLM", "Disables SMB"], 0,
  "Disable LLMNR and NBT-NS via Group Policy.")
M(2, "Session hijacking risk is highest when session tokens are:", ["Long-lived, sent over HTTP and accessible to JavaScript", "Short-lived and HttpOnly", "Rotated on login", "Bound to TLS"], 0,
  "Combine short lifetimes, rotation and cookie flags.")
M(2, "A JWT stored in a cookie with HttpOnly and Secure flags is protected against:", ["Theft via XSS JavaScript and sniffing over HTTP", "CSRF automatically", "All attacks", "Server compromise"], 0,
  "CSRF still needs SameSite or anti-CSRF tokens.")

mod("m11"); topic("More")
M(2, "Which Kali tool crafts and replays 802.11 frames and captures WPA handshakes?", ["aireplay-ng / airodump-ng (Aircrack-ng suite)", "sqlmap", "jadx", "Lynis"], 0,
  "airmon-ng puts the card in monitor mode first.")
M(2, "Which Kali tool generates custom wordlists from a target website's text?", ["CeWL", "Nikto", "Hydra", "ffuf"], 0,
  "Company-specific words make password guessing more effective.")
M(2, "Crunch in Kali is used to:", ["Generate wordlists from character sets and patterns", "Scan ports", "Decompile APKs", "Sniff traffic"], 0,
  "e.g. crunch 8 8 0123456789 creates all 8-digit numbers.")
M(2, "Which Kali tool would you use for fast web fuzzing of parameters and paths?", ["ffuf", "Maltego", "Autopsy", "Ettercap"], 0,
  "ffuf -u http://target/FUZZ -w wordlist.txt")
M(2, "The textbook 'BackTrack 4' refers to:", ["The predecessor distribution of Kali Linux", "A Metasploit module", "An Android version", "A Wi-Fi standard"], 0,
  "Concepts carry over; tool paths and versions changed.")
M(2, "Why is it recommended to run Kali tools as a normal user with sudo rather than as root all the time?", ["It reduces the impact of mistakes and malicious files", "Tools run faster", "Root is disabled", "It's required by licence"], 0,
  "Least privilege applies to testers too.")

mod("m14"); topic("More")
M(2, "iOS equivalent of Android's exported components risk includes:", ["Custom URL schemes and universal links that accept untrusted input", "Content providers", "Broadcast receivers", "SMB shares"], 0,
  "Deep links on both platforms must validate input.")
M(2, "An Android deep link like bank://transfer?to=123&amount=5000 that performs actions without confirmation is risky because:", ["Any website or app can trigger it, causing unwanted actions", "It's encrypted", "It needs root", "It's only for iOS"], 0,
  "Validate deep-link parameters and require user confirmation for sensitive actions.")
M(2, "Which Drozer module sniffs broadcasts for a given action?", ["app.broadcast.sniff", "app.package.list", "scanner.provider.injection", "app.activity.start"], 0,
  "Sensitive data in broadcasts can be read by any registered receiver.")
M(2, "Which mitigation addresses OWASP Mobile M7 (Insufficient Binary Protections)?", ["Obfuscation (R8), tamper/integrity checks and Play Integrity attestation", "Using HTTP", "Logging tokens", "Exporting activities"], 0,
  "These raise the cost of reverse engineering and repackaging.")
M(2, "Which mitigation addresses OWASP Mobile M5 (Insecure Communication)?", ["TLS 1.2+ for all traffic, no cleartext, proper certificate validation and pinning where appropriate", "Storing data in SharedPreferences", "Disabling obfuscation", "Removing permissions"], 0,
  "Network Security Config makes these settings explicit.")
M(2, "Which mitigation addresses OWASP Mobile M9 (Insecure Data Storage)?", ["Avoid storing sensitive data; if needed, encrypt with Keystore-backed keys", "Store it on SD card", "Log it", "Use Base64"], 0,
  "Base64 is encoding, not encryption.")
M(2, "Testing a mobile app's API with Burp shows the server trusts a client-sent field 'isPremium=true'. Category?", ["Insecure Authorization (M3): server trusts client-side state", "M9 Storage", "M10 Crypto", "M7 Binary"], 0,
  "Server must decide entitlements, not the client.")

mod("m12"); topic("More")
M(2, "A Service that keeps running with a visible notification is called a:", ["Foreground service", "Bound service", "Intent filter", "Fragment"], 0,
  "Android restricts background services; foreground services show a notification.")
M(2, "A Fragment in Android is:", ["A reusable portion of UI with its own lifecycle, hosted in an activity", "A broken APK", "A permission", "A database row"], 0,
  "Fragments let you build flexible multi-pane layouts.")
M(2, "Which file holds app string resources and sometimes leaked secrets?", ["res/values/strings.xml", "AndroidManifest.xml", "lib/arm64-v8a/libc.so", "META-INF/CERT.RSA"], 0,
  "Developers sometimes put API keys here 'for convenience'.")
M(2, "Which Android component would a music app use to keep playing when the screen is off?", ["Service", "Activity", "ContentProvider", "Layout"], 0,
  "Typically a foreground service with a media notification.")
M(2, "The 'Back' button by default causes the current activity to:", ["Finish (onPause → onStop → onDestroy)", "Restart", "Rotate", "Crash"], 0,
  "Newer Android versions may keep root activities in memory instead.")

mod("m13"); topic("More")
M(2, "SafetyNet Attestation was replaced by:", ["Play Integrity API", "Drozer", "MobSF", "Frida"], 0,
  "It lets backends verify genuine app binaries and devices.")
M(2, "'Magisk' is commonly used to:", ["Root Android devices systemlessly and hide root from some apps", "Decompile APKs", "Scan networks", "Sign APKs"], 0,
  "Testers use it to install Burp's CA in the system store via modules.")
M(2, "Which command lists files in an app's private directory on a rooted device?", ["adb shell su -c ls /data/data/com.app", "adb install", "adb logcat", "adb devices"], 0,
  "Look for shared_prefs, databases and files folders.")
M(2, "Dynamic analysis of clipboard usage is important because:", ["Copied passwords or OTPs may be readable by other apps (older Android)", "Clipboards are encrypted", "Apps can't use the clipboard", "It's only cosmetic"], 0,
  "Android 10+ restricts background clipboard access; 13+ shows a toast.")
M(2, "Keyboard caching risk on Android is reduced by:", ["Using inputType textPassword / textNoSuggestions on sensitive fields", "Bigger fonts", "Dark mode", "Using a Spinner"], 0,
  "Keyboards may otherwise learn and suggest sensitive input.")
M(2, "Which Unit 3 technique would show whether an app stores data in plaintext after login?", ["Dynamic analysis: inspect /data/data/<pkg>/ before and after login", "Static manifest review only", "Nmap scan", "WHOIS"], 0,
  "Compare file contents to see what the app writes.")
