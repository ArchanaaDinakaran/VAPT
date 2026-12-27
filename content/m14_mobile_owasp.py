from qb import *
mod("m14")

topic("OWASP Mobile Top 10 (2024)")
O(2, "Order the OWASP Mobile Top 10 (2024) from M1 to M5.",
  ["M1 Improper Credential Usage", "M2 Inadequate Supply Chain Security", "M3 Insecure Authentication/Authorization",
   "M4 Insufficient Input/Output Validation", "M5 Insecure Communication"],
  "The 2024 list replaced the 2016 list, the first update in eight years.")
O(2, "Order the OWASP Mobile Top 10 (2024) from M6 to M10.",
  ["M6 Inadequate Privacy Controls", "M7 Insufficient Binary Protections", "M8 Security Misconfiguration",
   "M9 Insecure Data Storage", "M10 Insufficient Cryptography"],
  "Know both the numbers and the names.")
X(2, "Match the finding to its OWASP Mobile 2024 category.",
  [("Hard-coded API credentials in the APK", "M1 Improper Credential Usage"), ("Outdated vulnerable SDK bundled in the app", "M2 Inadequate Supply Chain Security"),
   ("Changing userId in an API call shows another user's data", "M3 Insecure Authentication/Authorization"),
   ("App accepts any TLS certificate", "M5 Insecure Communication"), ("Tokens stored in plaintext SharedPreferences", "M9 Insecure Data Storage")],
  "Mapping findings to a standard category makes reports clearer.")
X(2, "Match more findings to OWASP Mobile 2024.",
  [("App collects contacts it doesn't need and logs location", "M6 Inadequate Privacy Controls"),
   ("No obfuscation or tamper detection; easily repackaged", "M7 Insufficient Binary Protections"),
   ("Exported activity and debuggable=true in production", "M8 Security Misconfiguration"),
   ("AES-ECB with a hard-coded key", "M10 Insufficient Cryptography"),
   ("SQL injection via a content provider", "M4 Insufficient Input/Output Validation")],
  "Some findings could fit more than one; choose the root cause.")
X(3, "Match the OWASP Mobile Top 10 (2016) categories by number.",
  [("M1 (2016)", "Improper Platform Usage"), ("M2 (2016)", "Insecure Data Storage"), ("M3 (2016)", "Insecure Communication"),
   ("M4 (2016)", "Insecure Authentication"), ("M5 (2016)", "Insufficient Cryptography")],
  "Older textbooks and slides still use the 2016 list. M6-M10 (2016): Insecure Authorization, Client Code Quality, Code Tampering, Reverse Engineering, Extraneous Functionality.")
M(2, "In the OWASP Mobile Top 10 (2016), 'Extraneous Functionality' (M10) refers to:", ["Hidden backdoors or debug features left in production", "Too many UI controls", "Extra languages", "Big APK size"], 0,
  "e.g. a hidden admin screen or a test endpoint that skips authentication.")
M(2, "OWASP MASVS is:", ["The Mobile Application Security Verification Standard: security requirements for mobile apps", "A scanner", "An Android version", "A malware family"], 0,
  "MASTG (Mobile Application Security Testing Guide) explains how to test each MASVS control.")
M(2, "The OWASP MASTG is used by testers as:", ["A detailed manual of techniques for testing mobile app security", "A list of CVEs", "A reporting template only", "A device emulator"], 0,
  "It's the mobile counterpart to the web WSTG.")
M(2, "Which category fits: 'The app uses HTTP instead of HTTPS for the login API'?", ["M5 Insecure Communication", "M9 Insecure Data Storage", "M7 Insufficient Binary Protections", "M2 Supply Chain"], 0,
  "Credentials in cleartext can be sniffed on any shared network.")
M(2, "Which category fits: 'The app only hides the admin button in the UI, but the API allows any user to call admin functions'?", ["M3 Insecure Authentication/Authorization", "M6 Privacy Controls", "M10 Cryptography", "M5 Communication"], 0,
  "Authorization must be enforced server-side.")
M(2, "Which category fits: 'An attacker repackages the APK with malware and republishes it'?", ["M7 Insufficient Binary Protections", "M1 Credential Usage", "M4 Validation", "M9 Data Storage"], 0,
  "Integrity checks (e.g. Play Integrity API) and obfuscation raise the bar.")

topic("Drozer")
M(1, "Drozer is:", ["A security assessment framework for Android that interacts with app components through IPC", "A web scanner", "A password cracker", "A hex editor"], 0,
  "It plays the role of a malicious app installed on the device to test the target app's exported components.")
O(2, "Order the Drozer setup steps.",
  ["Install the Drozer agent APK on the device/emulator", "Start the agent's embedded server", "adb forward tcp:31415 tcp:31415",
   "Run 'drozer console connect' on the PC"],
  "31415 is Drozer's default port.")
T(2, "Type the adb command to forward Drozer's default port 31415.", ["adb forward tcp:31415 tcp:31415"],
  "This links your PC to the agent running on the device.")
T(1, "Type the command to connect the Drozer console.", ["drozer console connect"],
  "You'll get a dz> prompt.")
X(2, "Match the Drozer module to its purpose.",
  [("app.package.list -f bank", "Find packages matching 'bank'"), ("app.package.info -a <pkg>", "Show package details and permissions"),
   ("app.package.attacksurface <pkg>", "Count exported activities, receivers, providers, services"),
   ("app.activity.info -a <pkg>", "List exported activities"), ("app.provider.info -a <pkg>", "List content providers")],
  "In Drozer, prefix each with 'run'.")
T(2, "Type the Drozer command to show the attack surface of com.example.bank.", ["run app.package.attacksurface com.example.bank"],
  "Example output: '3 activities exported, 2 content providers exported...'")
T(2, "Type the Drozer command to start the exported activity com.example.bank.AdminActivity of package com.example.bank.",
  ["run app.activity.start --component com.example.bank com.example.bank.AdminActivity"],
  "If an admin screen opens without login, that's an authentication bypass via an exported activity.")
T(2, "Type the Drozer scanner command to find content URIs exposed by com.example.bank.", ["run scanner.provider.finduris -a com.example.bank"],
  "Then query any accessible URIs with app.provider.query.")
T(2, "Type the Drozer command to query the URI content://com.example.bank.provider/users.", ["run app.provider.query content://com.example.bank.provider/users"],
  "Use --projection and --selection to test for SQL injection.")
T(3, "Type the Drozer scanner command that tests com.example.bank's content providers for SQL injection.", ["run scanner.provider.injection -a com.example.bank"],
  "It tries injection in projection and selection parameters.")
M(2, "The Drozer module scanner.provider.traversal tests for:", ["Path traversal in file-backed content providers", "XSS", "Weak passwords", "ARP spoofing"], 0,
  "A vulnerable provider might let you read ../../../../etc/hosts or the app's private files.")
OUT(2, "Interpret this Drozer output.",
"""dz> run app.package.attacksurface com.vuln.diva
Attack Surface:
  4 activities exported
  1 broadcast receivers exported
  2 content providers exported
  0 services exported
    is debuggable""",
  ["Several components are exposed to other apps and the app is debuggable: investigate each exported component", "The app is fully secure",
   "Only services are exposed", "Drozer failed"], 0,
  "DIVA is an intentionally vulnerable app. Each exported component is a potential entry point.")
OUT(2, "What does this Drozer result show?",
"""dz> run app.provider.query content://jakhar.aseem.diva.provider.notesprovider/notes
| _id | title      | note                         |
| 5   | Exercise   | Alright, 50 push ups...       |
| 4   | Expense    | Spent too much on shopping   |""",
  ["An exported content provider leaks private notes to any app without permission", "Notes are encrypted", "Access was denied", "SQL syntax error"], 0,
  "Fix: android:exported=false or protect it with a signature-level permission.")
M(2, "Sending a crafted broadcast to an exported receiver with Drozer (app.broadcast.send) tests whether:", ["The receiver performs sensitive actions without verifying the sender", "The device has Wi-Fi", "SMS is enabled", "The APK is signed"], 0,
  "Example: a receiver that changes a password when it gets a broadcast.")

topic("Burp Suite for mobile")
M(1, "Burp Suite is used in mobile testing to:", ["Intercept, inspect and modify the app's HTTP(S) traffic to its backend", "Decompile APKs", "Root phones", "Write layouts"], 0,
  "The phone's proxy points to Burp running on your laptop.")
X(2, "Match the Burp tool.",
  [("Proxy", "Intercepts and lets you modify live requests"), ("Repeater", "Manually resend and tweak a single request"),
   ("Intruder", "Automate payload attacks such as brute force or fuzzing"), ("Decoder", "Encode/decode Base64, URL, hex"),
   ("Comparer", "Diff two responses")],
  "Repeater is the workhorse for testing IDOR and injection in mobile APIs.")
M(2, "Burp's proxy listener should bind to 'All interfaces' for mobile testing because:", ["The phone connects over the network, not from localhost", "It's faster", "It encrypts traffic", "Burp requires it for licensing"], 0,
  "Phone and laptop must be on the same network.")
M(2, "To get Burp's CA certificate on the device, you can browse to:", ["http://burp (with the proxy set) and download the cert", "google.com", "the Play Store", "127.0.0.1:31415"], 0,
  "Rename cacert.der to .cer/.crt to install it on Android.")
M(2, "After installing Burp's certificate as a 'user' CA on Android 7+, many apps still fail because:", ["Apps don't trust user CAs by default since Android 7", "The cert expired", "Burp is offline", "Wi-Fi is off"], 0,
  "On a rooted device/emulator, move it to the system store, or use apps that opt in via network security config.")
M(2, "Testing an IDOR in a mobile banking API with Burp Repeater means:", ["Changing an account/user ID in a request to see if you get another user's data", "Brute-forcing the PIN", "Cracking TLS", "Scanning ports"], 0,
  "IDOR = Insecure Direct Object Reference, an authorization failure.")
OUT(2, "You changed the ID in this request and received another customer's data. What is the finding?",
"""GET /api/v1/accounts/10432/statement HTTP/1.1
Authorization: Bearer eyJhbGciOi...(your token)
---- response ----
{"accountId":10432,"name":"R. Kumar","balance":"85,210.00"}""",
  ["IDOR / broken object-level authorization: the server doesn't check account ownership", "Insecure storage", "Weak cryptography", "No issue"], 0,
  "Critical in banking. Fix: verify server-side that the authenticated user owns the requested object.")

topic("Hybrid app security")
M(1, "Hybrid apps (Cordova, Ionic, Capacitor) render their UI using:", ["A WebView running HTML/CSS/JavaScript", "Native Android views only", "Flash", "OpenGL only"], 0,
  "This brings web vulnerabilities like XSS into the mobile app.")
M(2, "Why is XSS more dangerous in a hybrid app than on a normal website?", ["Injected JS may access native features (files, camera, contacts) through the plugin bridge", "It isn't", "Hybrid apps don't use JS", "WebViews block all JS"], 0,
  "XSS can escalate to device-level access.")
M(2, "addJavascriptInterface() in a WebView is risky because:", ["It exposes Java objects to JavaScript; untrusted content could call them", "It disables JS", "It encrypts the bridge", "It's deprecated for performance only"], 0,
  "On API < 17 it even allowed arbitrary code execution via reflection. Only load trusted content.")
MS(2, "Hybrid app security best practices: (Select all)",
  ["Use a strict Content Security Policy (CSP)", "Allow-list navigation and network domains", "Keep frameworks and plugins updated", "Load remote JS from any CDN over HTTP"], [0, 1, 2],
  "Remote code over HTTP can be swapped by a MITM attacker.")
M(2, "In Cordova, the 'access origin=\"*\"' setting in config.xml means:", ["The app can load/request resources from any domain, which is too permissive", "No network access", "Only HTTPS", "Only localhost"], 0,
  "Restrict to the domains the app actually needs.")
M(2, "Unpacking a hybrid APK often reveals the app's logic in:", ["assets/www/ as readable HTML/JS files", "classes.dex only", "lib/ only", "Nothing; it's compiled"], 0,
  "JS can be minified but is easy to read. Any secrets there are exposed.")
M(2, "React Native apps bundle their JavaScript in:", ["index.android.bundle (in assets/)", "classes.dex", "strings.xml", "libc.so"], 0,
  "Hermes-compiled bundles need extra tools (e.g. hermes-dec) to read.")
M(2, "Allowing file:// access with setAllowFileAccessFromFileURLs(true) in a WebView can lead to:", ["Malicious local HTML reading other local files and exfiltrating them", "Faster loading", "Better caching", "Root access"], 0,
  "Keep WebView file access disabled unless required.")

topic("Real-world case studies")
M(2, "The 'StrandHogg' vulnerability (2019) let malicious Android apps:", ["Show fake screens on top of legitimate apps to steal credentials (task hijacking)", "Crash Wi-Fi", "Crack PINs", "Disable SELinux"], 0,
  "It abused the taskAffinity and task reparenting behaviour.")
M(2, "Overlay/accessibility-abuse banking trojans (e.g. Anatsa, Cerberus) steal data by:", ["Abusing Accessibility Services and overlays to read screens and capture input", "SQL injection", "Port scanning", "Breaking AES"], 0,
  "Users are tricked into granting Accessibility permission.")
M(2, "A real-world lesson from many Indian fintech/app leaks (e.g. exposed cloud buckets or APIs) is:", ["Backend misconfigurations often leak more data than the app itself", "Mobile apps can't leak data", "Only iOS is affected", "Encryption is never needed"], 0,
  "Mobile security testing must include the APIs and cloud storage behind the app.")
M(2, "Fake 'loan' or 'investment' apps that harvest contacts and photos are mainly an example of:", ["Excessive permissions and privacy abuse (M6)", "Native library exploitation", "DNS spoofing", "SQL injection"], 0,
  "Review requested permissions critically: why does a loan app need your contacts?")
M(2, "DIVA, InsecureBankv2 and OWASP's UnCrackable apps are:", ["Intentionally vulnerable Android apps for legal practice", "Real banking apps", "Malware", "Emulators"], 0,
  "Use them with jadx, Drozer, Frida and Burp to practise the whole Unit 3 workflow.")
O(2, "Order a complete Android app security assessment.",
  ["Get the APK and define scope", "Static analysis: manifest, decompiled code, secrets", "Set up device: root, Frida, Burp proxy & CA",
   "Dynamic analysis: traffic, storage, runtime hooks", "Component testing with Drozer", "Backend API testing", "Report with OWASP Mobile mapping and fixes"],
  "This mirrors the Unit 3 syllabus from start to finish.")
MS(2, "Good mitigations to recommend for a vulnerable Android app: (Select all)",
  ["Set exported=false or protect components with signature permissions", "Store secrets in the Android Keystore / EncryptedSharedPreferences",
   "Enforce TLS with certificate pinning and no trust-all managers", "Move all security checks into the client app"], [0, 1, 2],
  "Security checks must be enforced server-side; the client is attacker-controlled.")
M(2, "Google Play Protect and Play Integrity API help by:", ["Scanning for harmful apps and letting backends verify the app/device is genuine", "Encrypting all apps", "Removing root", "Blocking Wi-Fi"], 0,
  "Server-side integrity checks are much harder to bypass than client-only root checks.")
