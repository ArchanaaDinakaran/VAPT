# PenPath: VAPT learning app (24CYS335)

An offline app (Windows desktop + Android) that teaches Vulnerability Assessment & Penetration Testing the way a real engagement runs, mapped exactly to the 24CYS335 syllabus (Units 1–3).

**What's inside**
- **1,009 questions** across 14 modules in 7 formats: multiple choice (700), terminal commands (126), match pairs (86), read-the-output (31), select-all (30), put-in-order (25), spot-the-vulnerable-line (11). Every question has an explanation.
- **169 flashcards** with spaced repetition (SM-2), plus an automatic **Mistakes deck**: every wrong answer becomes a card.
- **Briefings** (key ideas) for each module before practice.
- **Smart practice**: unseen and previously-missed questions come first. Filter by difficulty and type.
- **Arena**: timed Boss Fights per unit (graded S–D), a Quizlet-style **Match Rush**, and a **CVSS v3.1 lab** with 8 scoring scenarios.
- **Question Bank** (GfG-style): search, filter and save every question.
- **Progress**: mastery per module, weakest topics, activity heatmap, streak. **No leaderboard**: only your own personal bests.
- Fully offline. No accounts. Progress stays on the device (export/import from the Progress tab).

---

## A. Run on Windows (ready-made, no setup)

1. Download **PenPath-Windows.zip**.
2. Right-click it → **Extract All…** → **Extract**.
3. Open the extracted folder **PenPath-win32-x64** → double-click **PenPath.exe**.
4. If Windows shows "Windows protected your PC" (the app isn't code-signed), click **More info** → **Run anyway**.

Tip: right-click `PenPath.exe` → **Send to** → **Desktop (create shortcut)**.

---

## B. Build the Android app (APK), step by step

You do this once on a laptop. It takes about 30–60 minutes the first time, mostly downloads.

### 1. Install the tools
1. **Node.js 20 or newer**: go to https://nodejs.org → download the **LTS** installer → run it with default options.
2. **Android Studio 2024.2.1 or newer**: go to https://developer.android.com/studio → **Download Android Studio** → install with default options → open it once and let the **Setup Wizard** finish (choose **Standard**). It installs the Android SDK and Java for you.

### 2. Get the project ready
1. Right-click **PenPath-source.zip** → **Extract All…** → type `C:\` as the destination → **Extract**. You now have `C:\PenPath` (a short path without spaces or OneDrive avoids build errors).
2. Open that folder in File Explorer, click the address bar, type `cmd` and press **Enter**. A terminal opens in the folder.
3. Run these one at a time:
   ```
   npm install
   npx cap sync android
   npx cap open android
   ```
   The last command opens the project in Android Studio. If it can't find Android Studio, open Android Studio yourself → **Open** → choose `C:\PenPath\android` → **OK**.

### 3. Build the APK in Android Studio
1. Wait for **Gradle sync** to finish (bottom status bar; 5–15 minutes the first time, needs internet).
   - If asked to **Upgrade Android Gradle Plugin**, click **Don't remind me** / cancel. The project is already configured.
2. Menu: **Build** → **Build App Bundle(s) / APK(s)** → **Build APK(s)**.
   (In newer Android Studio versions this is **Build** → **Generate App Bundles or APKs** → **Generate APKs**.)
3. When the "Build APK(s)" pop-up appears at the bottom right, click **locate**. Your file is
   `android\app\build\outputs\apk\debug\app-debug.apk`.

### 4. Install on a phone
- **Easiest:** send `app-debug.apk` to the phone (WhatsApp to yourself, Drive or USB) → tap it → allow **Install unknown apps** for that app when asked → **Install**.
- **Or with a USB cable:** on the phone, Settings → About phone → tap **Build number** 7 times → go back → Developer options → turn on **USB debugging**. Plug in, then press the green **▶ Run** button in Android Studio.

### If something goes wrong
| Problem | Fix |
|---|---|
| `npm` is not recognized | Close and reopen the terminal after installing Node.js, or restart the laptop. |
| Gradle error about the JDK | Android Studio → **File → Settings → Build, Execution, Deployment → Build Tools → Gradle** → set **Gradle JDK** to the bundled **jbr-21** → **OK** → **File → Sync Project with Gradle Files**. |
| "SDK location not found" | Open the `android` folder from inside Android Studio (step 2.3). It creates `local.properties` automatically. |
| Build is very slow | Normal the first time. Later builds take under a minute. |

---

## C. Editing questions (for your team)

Questions live as readable Python in `content/` (one file per module, e.g. `content/m09_sqli.py`). The helpers are documented in `content/qb.py`:
`M()` multiple choice · `MS()` select-all · `TF()` true/false · `O()` order · `X()` match · `T()` terminal · `OUT()` read-output · `S()` spot-the-vuln.
Module briefings and flashcards are in `content/meta.py`.

After editing, rebuild the data file. Python 3 must be installed: https://python.org.
```
python content/build.py
```
It validates everything (duplicate questions, wrong answer indexes and so on) and writes `www/data.js`. Then:
- Desktop: `npm start` to test, `npm run pack:win` to rebuild the Windows app into `dist/`.
- Android: `npx cap sync android`, then build the APK again (section B3).

## Project structure
```
www/            the app itself (index.html, styles.css, app.js, data.js)
content/        question bank source + build/validation script
electron/       desktop wrapper (Electron)
android/        Android project (Capacitor), open this in Android Studio
assets/         app icons
```

## Tech
Vanilla HTML/CSS/JS (no framework) for one shared codebase. Electron 33 for desktop and Capacitor 7 for Android. Data is stored in localStorage on the device. `android:allowBackup` is set to `false` and a Content-Security-Policy is applied, practising what the course teaches.

⚠️ Practise offensive techniques only on systems you own or are explicitly authorised to test (DVWA, Metasploitable, DIVA, TryHackMe/HackTheBox labs).
