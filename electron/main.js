const { app, BrowserWindow, Menu, shell } = require("electron");
const path = require("path");

function createWindow() {
  const win = new BrowserWindow({
    width: 1100, height: 820, minWidth: 420, minHeight: 600,
    backgroundColor: "#0b0f14", title: "PenPath",
    icon: path.join(__dirname, "..", "assets", "icon.png"),
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true }
  });
  Menu.setApplicationMenu(null);
  win.loadFile(path.join(__dirname, "..", "www", "index.html"));
  // Never navigate away from the app; open external links in the real browser.
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url)) shell.openExternal(url); return { action: "deny" }; });
  win.webContents.on("will-navigate", (e, url) => { if (!url.startsWith("file://")) { e.preventDefault(); } });
}
app.whenReady().then(createWindow);
app.on("window-all-closed", () => app.quit());
