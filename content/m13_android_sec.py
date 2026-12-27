from qb import *
mod("m13")

topic("Android security model")
M(1, "Android app sandboxing is based on:", ["Each app running as its own Linux user ID (UID) with isolated data", "Apps sharing one user", "Antivirus scanning", "Encrypted Wi-Fi"], 0,
  "One app can't read another's /data/data directory unless the device is rooted or data is shared on purpose.")
X(1, "Match the Android security feature.",
  [("Application sandbox", "Isolates apps via separate UIDs"), ("Permissions", "Control access to sensitive APIs and data"),
   ("SELinux (enforcing)", "Mandatory access control limiting even system processes"), ("Verified Boot", "Ensures the OS hasn't been tampered with at boot"),
   ("App signing", "Proves updates come from the same developer")],
  "Defence in depth on mobile.")
X(2, "Match the permission protection level.",
  [("normal", "Low risk, granted automatically (e.g. INTERNET)"), ("dangerous", "Accesses private data; needs user approval at runtime"),
   ("signature", "Only granted to apps signed with the same certificate")],
  "Custom permissions for exported components should usually be 'signature'.")
M(2, "Runtime permissions (user prompts for dangerous permissions) were introduced in:", ["Android 6.0 (Marshmallow, API 23)", "Android 2.3", "Android 10", "Android 14"], 0,
  "Before that, all permissions were accepted at install time.")
MS(1, "Which are 'dangerous' permissions? (Select all)", ["READ_CONTACTS", "ACCESS_FINE_LOCATION", "CAMERA", "INTERNET"], [0, 1, 2],
  "INTERNET is a normal permission.")
M(2, "Rooting an Android device means:", ["Gaining root (superuser) access, bypassing parts of the security model", "Installing Android", "Factory resetting", "Updating apps"], 0,
  "Testers use rooted devices/emulators to inspect app data and hook apps. Apps may detect root.")
M(2, "Why do banking apps implement root detection?", ["A rooted device weakens the sandbox, so malware could read the app's data", "Rooted phones are slower", "It's required by Google for all apps", "To save battery"], 0,
  "Root detection can be bypassed (e.g. with Frida), so it's only a speed bump.")
M(2, "android:debuggable=\"true\" in a release app's manifest is risky because:", ["Anyone with adb can attach a debugger and access app data (run-as)", "It slows the app", "It changes the icon", "It disables permissions"], 0,
  "Release builds must have debuggable set to false.")
M(2, "android:allowBackup=\"true\" can be a finding because:", ["App data could be extracted with adb backup on older Android versions", "It deletes data", "It's required", "It encrypts data"], 0,
  "Set allowBackup=false or define backup rules excluding sensitive files.")
M(2, "The Android Keystore system is used to:", ["Store cryptographic keys so they're hard to extract (often hardware-backed)", "Store APK files", "Hold passwords in plaintext", "List permissions"], 0,
  "Keys in the Keystore can be used without exposing the raw key material to the app.")
M(2, "Network Security Configuration (Android 7+) lets an app:", ["Control trusted CAs, cleartext traffic and certificate pinning via XML", "Change Wi-Fi", "Root the device", "Disable SELinux"], 0,
  "From Android 7, apps don't trust user-installed CAs by default, so intercepting traffic needs extra steps.")
M(2, "From Android 9 (API 28), cleartext HTTP traffic is:", ["Blocked by default unless explicitly allowed", "Required", "Encrypted automatically", "Faster"], 0,
  "android:usesCleartextTraffic=\"true\" in the manifest re-enables it; that's a finding to check.")

topic("Reverse engineering")
M(1, "Reverse engineering an Android app means:", ["Analysing a compiled APK to understand its code and behaviour", "Writing an app backwards", "Uninstalling it", "Rooting the phone"], 0,
  "It's legal for authorised security testing; check licences and scope.")
X(1, "Match the RE tool to its purpose.",
  [("apktool", "Decode resources/manifest and disassemble to smali; rebuild APKs"), ("jadx / jadx-gui", "Decompile DEX to readable Java"),
   ("dex2jar + JD-GUI", "Convert DEX to JAR and view Java"), ("Ghidra / IDA", "Analyse native .so binaries"),
   ("MobSF", "Automated static and dynamic analysis framework")],
  "jadx is usually the fastest way to read app logic.")
T(1, "Type the apktool command to decode app.apk.", ["apktool d app.apk", "apktool decode app.apk"],
  "Creates a folder with readable AndroidManifest.xml, res/ and smali/ code.")
T(2, "Type the apktool command to rebuild the folder 'app' into an APK.", ["apktool b app", "apktool build app"],
  "Then sign it (apksigner/uber-apk-signer) before installing.")
M(2, "Smali is:", ["A human-readable assembly language for Dalvik bytecode", "A Kotlin library", "A layout format", "A network protocol"], 0,
  "Testers edit smali to patch checks (e.g. root detection), then rebuild.")
O(2, "Order the steps to patch an app's logic (in an authorised test).",
  ["Decode with apktool d", "Edit the smali code", "Rebuild with apktool b", "Sign the new APK", "Uninstall the original and install the patched APK"],
  "Signature mismatch prevents installing over the original, so uninstall first.")
M(2, "Code obfuscation (e.g. R8/ProGuard) makes reverse engineering harder by:", ["Renaming classes/methods to meaningless names and removing unused code", "Encrypting the network", "Rooting the device", "Removing the manifest"], 0,
  "It slows attackers down but doesn't make secrets safe.")
M(2, "Finding an API key hard-coded in strings.xml or Java code is a finding because:", ["Anyone can extract it from the APK", "It's encrypted", "It improves performance", "It's required"], 0,
  "Secrets belong on the server; use short-lived tokens for clients.")
T(2, "Type the command to search for the word 'api_key' recursively inside the decoded folder 'app'.", ["grep -r api_key app", "grep -ri api_key app", "grep -rn api_key app", "grep -R api_key app"],
  "Also search for http://, password, secret, token and firebase URLs.")
M(2, "A misconfigured Firebase database found in an APK (https://xxx.firebaseio.com/.json readable) means:", ["Anyone can read (or even write) the app's backend data", "Nothing", "Only the developer can read it", "It's encrypted"], 0,
  "A very common real-world mobile finding.")

topic("Static analysis")
M(1, "Static analysis of an app means:", ["Examining the code/APK without running it", "Running the app and watching traffic", "Fuzzing the server", "Physical testing"], 0,
  "Manifest review, decompiled code review, secrets search, library checks.")
MS(2, "What do you check in AndroidManifest.xml during static analysis? (Select all)",
  ["Exported components", "debuggable and allowBackup flags", "Requested permissions", "The app's star rating"], [0, 1, 2],
  "Also usesCleartextTraffic and networkSecurityConfig.")
M(2, "MobSF (Mobile Security Framework) static analysis gives:", ["An automated report of manifest issues, secrets, insecure code patterns and permissions", "A root exploit", "A Play Store listing", "A Wi-Fi password"], 0,
  "Great starting point; findings still need manual verification.")
S(2, "Click the insecure line in this Android code.",
  ["SharedPreferences sp = getSharedPreferences(\"auth\", MODE_PRIVATE);",
   "sp.edit().putString(\"password\", userPassword).apply();",
   "Log.d(\"Login\", \"Login button clicked\");",
   "startActivity(new Intent(this, HomeActivity.class));"], [1],
  "Storing the plaintext password in SharedPreferences: on a rooted device it's in /data/data/<pkg>/shared_prefs/auth.xml.", lang="java")
S(2, "Click the line that leaks sensitive data.",
  ["String token = response.getString(\"access_token\");",
   "Log.i(\"API\", \"Received token: \" + token);",
   "session.setToken(token);",
   "updateUi();"], [1],
  "Logging tokens exposes them in logcat. Strip sensitive logging from release builds.", lang="java")
S(3, "Click the insecure line(s) in this network code.",
  ["TrustManager[] trustAll = new TrustManager[]{ new X509TrustManager() {",
   "  public void checkServerTrusted(X509Certificate[] c, String a) { }",
   "  public X509Certificate[] getAcceptedIssuers() { return new X509Certificate[0]; } } };",
   "SSLContext ctx = SSLContext.getInstance(\"TLS\");",
   "ctx.init(null, trustAll, new SecureRandom());"], [1],
  "An empty checkServerTrusted accepts ANY certificate, enabling MITM. Never ship trust-all managers.", lang="java")
S(2, "Click the vulnerable line in this WebView setup.",
  ["WebView wv = findViewById(R.id.web);",
   "wv.getSettings().setJavaScriptEnabled(true);",
   "wv.addJavascriptInterface(new Bridge(), \"Android\");",
   "wv.loadUrl(getIntent().getStringExtra(\"url\"));"], [3],
  "Loading an attacker-controlled URL from an intent into a WebView with a JS bridge lets malicious pages call native code.", lang="java")
M(2, "Using AES in ECB mode or a hard-coded encryption key in an app is a finding under:", ["Insufficient Cryptography", "Insecure Communication only", "Improper Platform Usage only", "None"], 0,
  "ECB leaks patterns; hard-coded keys can be extracted from the APK.")
M(2, "Checking third-party SDK/library versions in an APK helps find:", ["Known vulnerable dependencies (supply-chain risk)", "The developer's salary", "Wi-Fi passwords", "Root status"], 0,
  "OWASP Mobile 2024 M2: Inadequate Supply Chain Security.")

topic("Dynamic analysis")
M(1, "Dynamic analysis means:", ["Testing the app while it runs: traffic, runtime behaviour, storage changes", "Reading source code only", "Writing documentation", "Static code review"], 0,
  "Combine with static analysis for full coverage.")
O(2, "Order the setup to intercept an Android app's HTTPS traffic with Burp.",
  ["Configure Burp proxy to listen on all interfaces", "Set the device's Wi-Fi proxy to Burp's IP:8080", "Install Burp's CA certificate on the device",
   "(Android 7+) make the cert trusted: system store on rooted device or network config", "Bypass certificate pinning if present", "Use the app and inspect requests in Burp"],
  "Each step removes one obstacle to MITM in a controlled test.")
M(2, "Certificate pinning means the app:", ["Only trusts a specific certificate or public key for its server", "Pins the app to the home screen", "Uses no TLS", "Trusts all CAs"], 0,
  "It blocks proxies like Burp, so testers bypass it with Frida/objection to examine the API.")
M(2, "Frida is:", ["A dynamic instrumentation toolkit to hook and modify app functions at runtime", "A static decompiler", "A Wi-Fi tool", "A layout editor"], 0,
  "It injects JavaScript into running processes. frida-server runs on the device.")
T(2, "Type the objection command (inside an objection session) to disable SSL pinning on Android.", ["android sslpinning disable"],
  "objection is built on Frida and wraps common tasks: objection -g <package> explore.")
T(2, "Type the objection command to disable root detection on Android.", ["android root disable"],
  "Shows why client-side root detection alone isn't a strong control.")
M(2, "Genymotion / Android Studio emulators are used in testing because:", ["They provide easily rooted, resettable devices for analysis", "They're faster than all phones", "Apps can't detect them", "They're required by law"], 0,
  "Some apps detect emulators; testers may need a physical rooted device.")
M(2, "During dynamic analysis, checking /data/data/<pkg>/ before and after login helps find:", ["Sensitive data written to local storage (tokens, passwords, PII)", "Network ports", "Server bugs", "The APK signature"], 0,
  "Look in shared_prefs/, databases/, files/ and cache/.")
T(2, "Type the adb command to open a shell as the debuggable app com.test.app (no root needed).", ["adb shell run-as com.test.app", "run-as com.test.app"],
  "run-as only works for debuggable apps, which is why debuggable=true is dangerous.")
M(2, "Testing the backend API used by a mobile app is important because:", ["Most serious issues (IDOR, broken auth) are server-side and reachable outside the app", "APIs can't have bugs", "The app is the only security layer", "It's out of scope always"], 0,
  "Attackers can call the API directly with Burp or curl.")

topic("Native library exploitation")
M(2, "Developers use the NDK and native libraries (.so) mainly for:", ["Performance-critical code, reuse of C/C++ code, or to hide logic", "Layouts", "Strings", "Permissions"], 0,
  "Many devs wrongly assume native code is safe from reverse engineering.")
M(2, "JNI (Java Native Interface) is:", ["The bridge that lets Java/Kotlin code call native C/C++ functions", "A JSON library", "A network protocol", "An APK signer"], 0,
  "Native functions are often named Java_com_package_Class_method in the .so file.")
MS(2, "Which vulnerability classes are typical in native libraries? (Select all)", ["Buffer overflows", "Use-after-free", "Format string bugs", "Missing HttpOnly flag"], [0, 1, 2],
  "Memory-corruption bugs exist because C/C++ don't check memory safety.")
M(2, "Which tools analyse native .so libraries?", ["Ghidra, IDA, radare2", "jadx only", "Burp only", "Drozer only"], 0,
  "Use 'strings' first for quick wins like hard-coded keys and URLs.")
T(2, "Type the command to extract printable strings from libnative.so.", ["strings libnative.so"],
  "Often reveals URLs, keys and function names.")
M(3, "Hooking a native function like strcmp in an app's .so with Frida's Interceptor can:", ["Reveal or bypass secret comparisons (e.g. license/PIN checks)", "Crash the server", "Change Wi-Fi", "Remove the manifest"], 0,
  "Client-side checks in native code are still controllable by the device owner.")
M(2, "Which mitigations make native exploitation harder?", ["ASLR, stack canaries, NX/DEP and compiler hardening flags", "Bigger APKs", "More permissions", "Disabling SELinux"], 0,
  "Android enables these by default for modern NDK builds.")
M(2, "Storing a secret key inside a native library instead of Java code:", ["Only slows attackers down; it can still be extracted", "Makes it perfectly secure", "Encrypts it automatically", "Hides it from Android"], 0,
  "Security through obscurity is not security.")
M(3, "The 'Stagefright' bugs (2015) were serious because:", ["Native media library flaws allowed remote code execution, potentially via a single MMS", "They were SQL injection", "They affected iOS only", "They needed physical access"], 0,
  "A classic case study of native code vulnerabilities on Android.")
