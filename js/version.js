const APP_VERSION = "1.0.0";

const versionLabel = document.createElement("span");
versionLabel.className = "app-version";
versionLabel.textContent = `v${APP_VERSION}`;
document.body.append(versionLabel);
