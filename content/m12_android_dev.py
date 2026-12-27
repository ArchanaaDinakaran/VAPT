from qb import *
mod("m12")

topic("Android architecture")
O(1, "Order the Android platform architecture layers from bottom to top.",
  ["Linux Kernel", "Hardware Abstraction Layer (HAL)", "Android Runtime (ART) & Native C/C++ Libraries", "Java API Framework", "System Apps"],
  "Security features exist at every layer, from kernel SELinux up to app permissions.")
M(1, "Android is built on top of which kernel?", ["Linux", "Windows NT", "XNU (macOS)", "FreeBSD"], 0,
  "Each app runs as a separate Linux user (UID), which is the basis of app sandboxing.")
M(2, "The Hardware Abstraction Layer (HAL) provides:", ["Standard interfaces exposing device hardware (camera, Bluetooth) to the framework", "The app store", "Java compilation", "Network encryption"], 0,
  "Vendors implement HAL modules for their specific hardware.")
M(2, "ART (Android Runtime) replaced which older runtime from Android 5.0 onwards?", ["Dalvik", "JVM HotSpot", "Mono", "V8"], 0,
  "ART uses ahead-of-time (and later hybrid JIT/AOT) compilation of DEX bytecode.")
M(2, "Android apps' compiled code is stored in which format inside the APK?", ["DEX (Dalvik Executable)", ".class files", ".exe", ".jar only"], 0,
  "classes.dex, classes2.dex... Tools like jadx decompile DEX back to Java-like code.")
M(2, "Native C/C++ libraries in an APK are stored as:", [".so files under lib/<abi>/", ".dll files", ".dex files", ".xml files"], 0,
  "ABIs include arm64-v8a, armeabi-v7a, x86 and x86_64.")
M(1, "Which file in every Android app declares its components, permissions and package name?", ["AndroidManifest.xml", "build.gradle only", "strings.xml", "MainActivity.java"], 0,
  "The manifest is the first thing a security tester reads.")
X(1, "Match the APK content to what it holds.",
  [("AndroidManifest.xml", "Components, permissions, app config (binary XML)"), ("classes.dex", "Compiled app code"),
   ("res/", "Compiled resources: layouts, images, strings"), ("lib/", "Native .so libraries"),
   ("META-INF/", "Signature and certificate files")],
  "An APK is just a ZIP archive. You can unzip it to look inside.")
M(1, "An APK file is essentially a:", ["ZIP archive", "ISO image", "Windows executable", "SQLite database"], 0,
  "But resources and the manifest are in binary form, so use apktool to decode them properly.")
M(2, "Android Studio is:", ["Google's official IDE for Android app development", "A malware scanner", "A Kali tool", "An emulator only"], 0,
  "It includes the Android Emulator, SDK Manager and Gradle build system.")
M(2, "Gradle in Android development is used to:", ["Build, manage dependencies and package the app", "Design layouts only", "Run Drozer", "Root devices"], 0,
  "Third-party libraries declared in Gradle are part of the supply chain risk (OWASP Mobile M2).")
M(2, "The package name (e.g. com.example.bank) uniquely identifies:", ["An app on the device and in the Play Store", "A user", "A layout", "A permission"], 0,
  "Testers use it with adb and drozer commands.")

topic("App types")
X(1, "Match the mobile app type.",
  [("Native app", "Built with platform languages (Kotlin/Java for Android) and full device access"),
   ("Web app", "Runs in the mobile browser, not installed"),
   ("Hybrid app", "Web technologies (HTML/JS) inside a native WebView container")],
  "Each type has different security concerns. Hybrid apps add WebView and JS bridge risks.")
MS(2, "Which are hybrid/cross-platform frameworks? (Select all)", ["Apache Cordova / Ionic", "Capacitor", "React Native", "Android NDK"], [0, 1, 2],
  "React Native and Flutter are 'cross-platform' (not WebView-based UI), often grouped with hybrid. The NDK is for native C/C++.")
M(2, "Flutter apps are written in which language?", ["Dart", "Kotlin", "Swift", "JavaScript"], 0,
  "Flutter compiles to native code, which makes reverse engineering different (libapp.so).")
M(2, "Which language is Google's preferred language for Android development since 2019?", ["Kotlin", "Java", "C#", "Python"], 0,
  "Java is still fully supported.")

topic("Application components")
X(1, "Match the Android component to its role.",
  [("Activity", "A single screen with a user interface"), ("Service", "Background work without UI"),
   ("Broadcast Receiver", "Responds to system-wide or app broadcasts"), ("Content Provider", "Shares structured data between apps")],
  "These four components are exactly what Drozer enumerates as the 'attack surface'.")
M(1, "An Intent in Android is:", ["A messaging object used to request an action from another component", "A layout file", "A permission", "A database"], 0,
  "Intents start activities, services and deliver broadcasts.")
X(2, "Match the intent type.",
  [("Explicit intent", "Names the exact component to start"), ("Implicit intent", "Declares an action; the system finds a matching app")],
  "Sensitive data should never be sent in implicit intents, since another app may receive them.")
M(2, "An intent filter in the manifest:", ["Declares which implicit intents a component can respond to", "Blocks malware", "Encrypts intents", "Filters network traffic"], 0,
  "Before Android 12, adding an intent filter made a component exported by default.")
M(2, "android:exported=\"true\" on a component means:", ["Other apps can invoke it", "It's hidden", "It's encrypted", "It only runs in debug"], 0,
  "Exported components without permission checks are a top Android finding.")
M(2, "From Android 12 (API 31), components with intent filters must:", ["Explicitly declare android:exported", "Not use intents", "Be services", "Use Kotlin"], 0,
  "This change was made to reduce accidental exposure.")
M(2, "A PendingIntent allows:", ["Another app to perform an action later with your app's identity and permissions", "Delayed compilation", "Offline layouts", "Root access"], 0,
  "Mutable PendingIntents can be hijacked; Android 12 requires FLAG_IMMUTABLE or FLAG_MUTABLE.")
M(2, "Which component type is accessed through 'content://' URIs?", ["Content Provider", "Activity", "Service", "Broadcast Receiver"], 0,
  "Exported providers may leak data or be vulnerable to SQL injection and path traversal.")

topic("Activity lifecycle")
O(1, "Order the Activity lifecycle callbacks when an activity starts and comes to the foreground.",
  ["onCreate()", "onStart()", "onResume()"],
  "After onResume() the activity is running and interactive.")
O(2, "Order the callbacks when the user leaves an activity and it is destroyed.",
  ["onPause()", "onStop()", "onDestroy()"],
  "onPause is quick; save lightweight state there. onStop when no longer visible.")
M(1, "Which callback is where you typically call setContentView() to set the layout?", ["onCreate()", "onResume()", "onStop()", "onDestroy()"], 0,
  "onCreate runs once when the activity is first created.")
M(2, "When a user returns to a stopped activity, which callback is called before onStart()?", ["onRestart()", "onCreate()", "onPause()", "onDestroy()"], 0,
  "Sequence: onRestart → onStart → onResume.")
M(2, "When a dialog partially covers an activity, the activity goes to:", ["Paused (onPause)", "Destroyed", "Stopped", "Created"], 0,
  "Partially visible = paused; fully hidden = stopped.")
M(2, "Rotating the device by default causes the activity to:", ["Be destroyed and recreated (configuration change)", "Do nothing", "Crash always", "Close the app"], 0,
  "That's why managing state matters.")
X(2, "Match the lifecycle state to the callback that enters it.",
  [("Created", "onCreate()"), ("Started (visible)", "onStart()"), ("Resumed (interactive)", "onResume()"),
   ("Paused", "onPause()"), ("Stopped (not visible)", "onStop()")],
  "Knowing the lifecycle also helps testers understand when sensitive data stays in memory or on screen.")
M(2, "Why should sensitive screens set FLAG_SECURE?", ["To prevent screenshots and hide content in the recent-apps thumbnail", "To encrypt the database", "To speed up rendering", "To export the activity"], 0,
  "Banking apps use it so the app switcher doesn't show balances.")

topic("Managing state")
M(2, "onSaveInstanceState() is used to:", ["Save small UI state so it can be restored after recreation", "Save data to the cloud", "Encrypt files", "Destroy the activity"], 0,
  "The Bundle is restored in onCreate() or onRestoreInstanceState().")
M(2, "A ViewModel (Android Architecture Components) helps by:", ["Keeping UI data across configuration changes like rotation", "Encrypting data", "Creating layouts", "Running services"], 0,
  "It survives rotation, unlike plain activity fields.")
X(2, "Match the storage option.",
  [("SharedPreferences", "Small key-value settings (XML file)"), ("SQLite / Room", "Structured local database"),
   ("Internal storage", "Private files in /data/data/<package>/"), ("External storage", "Shared storage readable by other apps (with permission)")],
  "Storing passwords or tokens in plaintext SharedPreferences is a classic finding.")
M(2, "Where are an app's private files stored on Android?", ["/data/data/<package_name>/", "/sdcard/Download/", "/system/app/", "/proc/"], 0,
  "Only the app's UID (and root) can read it. On a rooted device, testers inspect it directly.")
M(2, "EncryptedSharedPreferences (Jetpack Security) helps protect:", ["Data stored in SharedPreferences using keys in the Android Keystore", "Network traffic", "Layouts", "Intents"], 0,
  "It's an easy fix for plaintext preference storage.")

topic("Layouts & UI controls")
X(1, "Match the layout to its behaviour.",
  [("LinearLayout", "Arranges children in a single row or column"), ("RelativeLayout", "Positions children relative to each other/parent"),
   ("ConstraintLayout", "Flexible positioning with constraints; recommended for complex UIs"),
   ("FrameLayout", "Stacks children on top of each other"), ("TableLayout", "Rows and columns like a table")],
  "ConstraintLayout reduces nested layouts and improves performance.")
X(1, "Match the UI control to its use.",
  [("TextView", "Display text"), ("EditText", "Text input"), ("Button", "Clickable action"),
   ("CheckBox", "Multiple independent on/off choices"), ("RadioButton (in RadioGroup)", "One choice from a set"), ("Spinner", "Dropdown selection")],
  "EditText fields are the main source of user input to test.")
M(2, "RecyclerView is used to:", ["Efficiently display large scrolling lists by reusing views", "Recycle memory manually", "Delete files", "Play video"], 0,
  "It replaced ListView for most use cases.")
M(2, "For a password field, EditText should use:", ["android:inputType=\"textPassword\"", "android:text=\"password\"", "android:hint only", "A TextView"], 0,
  "It masks input and stops the keyboard from learning/suggesting it.")
M(2, "A Toast is:", ["A short message that pops up briefly", "A crash report", "A background service", "A layout type"], 0,
  "Leaking sensitive data in Toasts or logs is a minor finding.")
M(2, "Layout files are stored in which resource folder?", ["res/layout/", "res/values/", "assets/", "lib/"], 0,
  "Strings go in res/values/strings.xml, where testers sometimes find hard-coded API keys.")
M(2, "Jetpack Compose is:", ["Android's modern declarative UI toolkit written in Kotlin", "A layout XML file", "A testing tool", "A database"], 0,
  "It replaces XML layouts with composable functions.")

topic("Building & tooling")
O(1, "Order the basic steps to build and run a new Android app.",
  ["Create a project in Android Studio", "Design the layout", "Write activity logic", "Build the APK with Gradle", "Run on emulator or device", "Sign the APK for release"],
  "Release APKs must be signed; debug APKs use an auto-generated debug key.")
M(2, "Every APK must be ___ before it can be installed.", ["Signed with a certificate", "Encrypted with AES", "Uploaded to Play Store", "Obfuscated"], 0,
  "After modifying an APK, testers must re-sign it (apksigner) before reinstalling.")
M(1, "ADB stands for:", ["Android Debug Bridge", "Android Device Builder", "App Data Backup", "Android Developer Browser"], 0,
  "The core command-line tool to talk to devices and emulators.")
X(1, "Match the adb command to its action.",
  [("adb devices", "List connected devices"), ("adb install app.apk", "Install an APK"), ("adb shell", "Open a shell on the device"),
   ("adb logcat", "View device logs"), ("adb pull /path/file", "Copy a file from device to PC")],
  "adb push copies the other way.")
T(1, "Type the adb command to install bank.apk.", ["adb install bank.apk"], "Use -r to reinstall/replace an existing app.")
T(2, "Type the adb shell command to list all installed package names.", ["adb shell pm list packages", "pm list packages"],
  "Add -3 to show only third-party apps.")
T(2, "Type the adb command to view device logs.", ["adb logcat"],
  "Apps that log tokens or passwords in logcat leak them to anyone with log access.")
M(2, "Developer options and USB debugging must be enabled to:", ["Use adb with a physical device", "Make calls", "Use Wi-Fi", "Install from Play Store"], 0,
  "Tap 'Build number' 7 times in Settings > About phone to unlock Developer options.")
M(2, "A minimum SDK / target SDK version affects security because:", ["Newer target SDKs enforce stricter security defaults (e.g. exported, cleartext rules)", "It changes the app's colour", "It has no effect", "It decides the price"], 0,
  "Apps targeting old SDKs keep insecure legacy behaviours.")
