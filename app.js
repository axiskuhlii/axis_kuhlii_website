(() => {
  const root = document.documentElement;
  const toggleBtn = document.getElementById("theme-toggle");
  const navLogo = document.getElementById("nav-logo");

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    if (navLogo) {
      navLogo.src = theme === "light"
        ? "assets/axis_kuhlii_logo_primary.svg"
        : "assets/axis_kuhlii_logo_light.svg";
    }
    if (toggleBtn) {
      toggleBtn.textContent = theme === "light" ? "Dark" : "Light";
    }
  }

  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      applyTheme(next);
    });
  }

  async function loadDevices() {
    const container = document.getElementById("device-list");
    if (!container) return;
    try {
      const resp = await fetch("./ota/devices.json", { cache: "no-store" });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      container.replaceChildren();

      for (const dev of data.devices || []) {
        const card = document.createElement("article");
        card.className = "device-card";

        const top = document.createElement("div");
        top.className = "device-top";
        const title = document.createElement("h3");
        title.textContent = `${dev.oem} ${dev.model}`;
        const badge = document.createElement("span");
        badge.className = "badge";
        badge.textContent = dev.status;
        top.append(title, badge);

        const notes = document.createElement("p");
        notes.textContent = dev.notes || "";

        const meta = document.createElement("div");
        meta.className = "device-meta";
        const info = document.createElement("span");
        info.textContent = `${dev.codename} · Android ${dev.android_version} (${dev.branch})`;
        const link = document.createElement("a");
        link.href = dev.device_tree_url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";
        link.textContent = "Device Tree";
        meta.append(info, link);

        card.append(top, notes, meta);
        container.appendChild(card);
      }
    } catch (err) {
      container.textContent = `Unable to load OTA device feed (${err.message}).`;
    }
  }

  loadDevices();
})();
