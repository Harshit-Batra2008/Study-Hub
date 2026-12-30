/* Study Hub v3 runtime: theme toggle, chapter switching, in-notes search,
 * copy buttons, quiz reveals, and localStorage progress tracking.
 * Zero external dependencies. Works on GitHub Pages and file:// offline.
 */
(() => {
  const CH_KEY = "study-hub-chapters-v1";
  const VALID = new Set(["not-started", "in-progress", "completed"]);

  // 1. Theme toggle (shares localStorage["color-scheme"] with C++ and Python DSA sites)
  const metaCS = document.querySelector('meta[name="color-scheme"]');
  const sysDark = () => window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  const applyScheme = (val) => {
    if (!metaCS) return;
    metaCS.content = val === "dark" || val === "light" ? val : "light dark";
  };
  document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!metaCS) return;
      const cur = metaCS.content === "dark" ? "dark" : metaCS.content === "light" ? "light" : (sysDark() ? "dark" : "light");
      const target = cur === "dark" ? "light" : "dark";
      const os = sysDark() ? "dark" : "light";
      try {
        if (target === os) { localStorage.removeItem("color-scheme"); applyScheme(null); }
        else { localStorage.setItem("color-scheme", target); applyScheme(target); }
      } catch (_) { applyScheme(target); }
    });
  });

  // 2. Mobile header nav drawer
  const menuBtn = document.querySelector("[data-menu-toggle]");
  const mobileNav = document.querySelector("#mobile-nav, [data-mobile-nav]");
  if (menuBtn && mobileNav) {
    menuBtn.addEventListener("click", () => {
      const open = mobileNav.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    mobileNav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => {
      mobileNav.classList.remove("is-open");
      menuBtn.setAttribute("aria-expanded", "false");
    }));
  }

  // 3. Mobile chapter sidebar drawer
  const sbBtn = document.querySelector("[data-sidebar-toggle]");
  const sb = document.querySelector("[data-reader-sidebar]");
  if (sbBtn && sb) {
    sbBtn.addEventListener("click", () => {
      const open = sb.classList.toggle("is-open");
      sbBtn.setAttribute("aria-expanded", String(open));
    });
  }

  // 4. Progress store
  const loadProg = () => {
    try {
      const raw = JSON.parse(localStorage.getItem(CH_KEY) || "{}");
      return raw && typeof raw === "object" ? raw : {};
    } catch (_) { return {}; }
  };
  const saveProg = (obj) => {
    try { localStorage.setItem(CH_KEY, JSON.stringify(obj)); } catch (_) {}
  };

  const syncProgressUI = () => {
    const map = loadProg();
    document.querySelectorAll("[data-ch-status]").forEach((sel) => {
      const id = sel.dataset.chStatus;
      const st = VALID.has(map[id]) ? map[id] : "not-started";
      sel.value = st;
      sel.dataset.val = st;
    });
    document.querySelectorAll("[data-ch-dot]").forEach((dot) => {
      const st = map[dot.dataset.chDot];
      dot.textContent = st === "completed" ? "Done" : st === "in-progress" ? "..." : "";
    });
    // Subject progress summary on reader hero
    const subjEl = document.querySelector("[data-subject-progress]");
    if (subjEl) {
      const ids = Array.from(document.querySelectorAll("[data-ch-status]")).map((s) => s.dataset.chStatus);
      const done = ids.filter((id) => map[id] === "completed").length;
      const prog = ids.filter((id) => map[id] === "in-progress").length;
      subjEl.textContent = `${done}/${ids.length} completed` + (prog ? `, ${prog} in progress` : "");
    }
    // Homepage progress tiles
    const homeDone = document.querySelector("[data-home-ch-done]");
    if (homeDone) {
      const vals = Object.values(map);
      homeDone.textContent = String(vals.filter((v) => v === "completed").length);
      const homeProg = document.querySelector("[data-home-ch-prog]");
      if (homeProg) homeProg.textContent = String(vals.filter((v) => v === "in-progress").length);
    }
    const dsaEl = document.querySelector("[data-home-dsa]");
    if (dsaEl) {
      try {
        const d = JSON.parse(localStorage.getItem("dsa-roadmap-done-v1") || "{}");
        dsaEl.textContent = String(d && typeof d === "object" ? Object.keys(d).length : 0);
      } catch (_) {}
    }
    const cppEl = document.querySelector("[data-home-cpp]");
    if (cppEl) {
      try {
        const arr = JSON.parse(localStorage.getItem("cpp_brocode_reviewed_v1") || "[]");
        cppEl.textContent = String(Array.isArray(arr) ? arr.length : 0);
      } catch (_) {}
    }
    // Per-subject counters on homepage
    document.querySelectorAll("[data-subj-done]").forEach((el) => {
      const prefix = el.dataset.subjDone + "/";
      const count = Object.entries(map).filter(([k, v]) => k.startsWith(prefix) && v === "completed").length;
      el.textContent = String(count);
    });
  };

  document.addEventListener("change", (e) => {
    const sel = e.target.closest("[data-ch-status]");
    if (!sel) return;
    const map = loadProg();
    if (sel.value === "not-started") delete map[sel.dataset.chStatus];
    else map[sel.dataset.chStatus] = sel.value;
    saveProg(map);
    syncProgressUI();
  });

  window.addEventListener("storage", (e) => {
    if (e.key === "color-scheme") applyScheme(e.newValue);
    if (e.key === CH_KEY) syncProgressUI();
  });

  // 5. Chapter navigation & Search within notes
  const articles = Array.from(document.querySelectorAll(".chapter-article"));
  const navBtns = Array.from(document.querySelectorAll("[data-show-ch]"));
  const searchInput = document.querySelector("[data-notes-search]");
  const searchBanner = document.querySelector("[data-search-banner]");
  const searchText = document.querySelector("[data-search-text]");
  const clearSearchBtn = document.querySelector("[data-search-clear]");
  let activeCh = articles[0] ? articles[0].id : "";

  const showChapter = (chId, scrollTop = true) => {
    const target = articles.find((a) => a.id === chId) || articles[0];
    if (!target) return;
    activeCh = target.id;
    articles.forEach((a) => a.classList.toggle("is-hidden", a.id !== activeCh));
    navBtns.forEach((b) => b.classList.toggle("is-active", b.dataset.showCh === activeCh));
    if (searchBanner) searchBanner.hidden = true;
    if (searchInput && searchInput.value) searchInput.value = "";
    if (sb && window.innerWidth <= 980) {
      sb.classList.remove("is-open");
      if (sbBtn) sbBtn.setAttribute("aria-expanded", "false");
    }
    if (history.replaceState) history.replaceState(null, "", "#" + activeCh);
    if (scrollTop) window.scrollTo({ top: 0, behavior: "smooth" });
  };

  if (articles.length) {
    // Handle URL hash pointing to a chapter OR an inner heading
    const initFromHash = () => {
      const h = location.hash.replace(/^#/, "");
      if (!h) { showChapter(articles[0].id, false); return; }
      const exact = articles.find((a) => a.id === h);
      if (exact) { showChapter(exact.id, false); return; }
      const inner = document.getElementById(h);
      const owner = inner && inner.closest(".chapter-article");
      if (owner) {
        showChapter(owner.id, false);
        setTimeout(() => inner.scrollIntoView({ behavior: "auto" }), 30);
      } else {
        showChapter(articles[0].id, false);
      }
    };
    initFromHash();

    document.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-show-ch]");
      if (btn) { showChapter(btn.dataset.showCh, true); return; }
      const chLink = e.target.closest('a[href^="#ch-"]');
      if (chLink) {
        const targetId = chLink.getAttribute("href").slice(1);
        const exact = articles.find((a) => a.id === targetId);
        if (exact) {
          e.preventDefault();
          showChapter(targetId, true);
        }
      }
    });

    // Show-all toggle for printing/search
    const showAllBtn = document.querySelector("[data-show-all-ch]");
    if (showAllBtn) {
      showAllBtn.addEventListener("click", () => {
        const allOpen = articles.every((a) => !a.classList.contains("is-hidden"));
        if (allOpen) showChapter(activeCh || articles[0].id, false);
        else {
          articles.forEach((a) => a.classList.remove("is-hidden"));
          navBtns.forEach((b) => b.classList.remove("is-active"));
          showAllBtn.textContent = "Single chapter view";
        }
        if (allOpen) showAllBtn.textContent = "View all chapters";
      });
    }

    if (searchInput) {
      searchInput.addEventListener("input", () => {
        const q = searchInput.value.trim().toLowerCase();
        if (!q) { showChapter(activeCh || articles[0].id, false); return; }
        let matched = 0;
        articles.forEach((a) => {
          const hit = a.textContent.toLowerCase().includes(q);
          a.classList.toggle("is-hidden", !hit);
          if (hit) matched++;
        });
        navBtns.forEach((b) => {
          const a = document.getElementById(b.dataset.showCh);
          b.classList.toggle("is-active", Boolean(a && !a.classList.contains("is-hidden")));
        });
        if (searchBanner && searchText) {
          searchBanner.hidden = false;
          searchText.textContent = `Showing ${matched} of ${articles.length} chapters matching "${searchInput.value.trim()}"`;
        }
      });
    }
    if (clearSearchBtn) {
      clearSearchBtn.addEventListener("click", () => showChapter(activeCh || articles[0].id, false));
    }
  }

  // 6. Quiz reveal buttons
  document.addEventListener("click", (e) => {
    const btn = e.target.closest(".reveal-btn");
    if (!btn) return;
    const panel = document.getElementById(btn.getAttribute("aria-controls"));
    if (!panel) return;
    const show = panel.hidden;
    panel.hidden = !show;
    btn.setAttribute("aria-expanded", String(show));
    btn.textContent = show ? (btn.dataset.hideLabel || "Hide answer") : (btn.dataset.showLabel || "Show answer");
  });

  // 7. Copy code buttons
  document.addEventListener("click", async (e) => {
    const btn = e.target.closest(".copy-btn");
    if (!btn) return;
    const code = btn.closest(".code-wrap")?.querySelector("pre code");
    if (!code) return;
    try { await navigator.clipboard.writeText(code.textContent); }
    catch (_) {
      const ta = document.createElement("textarea");
      ta.value = code.textContent;
      ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      document.execCommand("copy"); ta.remove();
    }
    const orig = btn.textContent;
    btn.textContent = "Copied";
    setTimeout(() => { btn.textContent = orig; }, 1400);
  });

  // 2. Escape key closes mobile drawers & clears active notes search
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    if (mobileNav && mobileNav.classList.contains("is-open")) {
      mobileNav.classList.remove("is-open");
      if (menuBtn) menuBtn.setAttribute("aria-expanded", "false");
    }
    if (sb && sb.classList.contains("is-open")) {
      sb.classList.remove("is-open");
      if (sbBtn) sbBtn.setAttribute("aria-expanded", "false");
    }
    if (searchInput && searchInput.value) {
      showChapter(activeCh || (articles[0] && articles[0].id), false);
    }
  });

  // 8. Export, Import & reset progress
  document.addEventListener("change", (e) => {
    const imp = e.target.closest("[data-import-progress]");
    if (!imp || !imp.files || !imp.files[0]) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(String(reader.result || "{}"));
        if (parsed.chapters && typeof parsed.chapters === "object") saveProg(parsed.chapters);
        if (parsed.dsaRoadmap && typeof parsed.dsaRoadmap === "object") {
          try { localStorage.setItem("dsa-roadmap-done-v1", JSON.stringify(parsed.dsaRoadmap)); } catch (_) {}
        }
        if (Array.isArray(parsed.cppReviewed)) {
          try { localStorage.setItem("cpp_brocode_reviewed_v1", JSON.stringify(parsed.cppReviewed)); } catch (_) {}
        }
        syncProgressUI();
      } catch (_) {
        window.alert("Invalid progress JSON file.");
      }
      imp.value = "";
    };
    reader.readAsText(imp.files[0]);
  });

  document.addEventListener("click", (e) => {
    if (e.target.closest("[data-export-progress]")) {
      const payload = {
        exportedAt: new Date().toISOString(),
        chapters: loadProg(),
        dsaRoadmap: (() => { try { return JSON.parse(localStorage.getItem("dsa-roadmap-done-v1") || "{}"); } catch (_) { return {}; } })(),
        cppReviewed: (() => { try { return JSON.parse(localStorage.getItem("cpp_brocode_reviewed_v1") || "[]"); } catch (_) { return []; } })(),
      };
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "study-hub-progress.json";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    }
    if (e.target.closest("[data-reset-progress]")) {
      if (window.confirm("Reset chapter progress for Git, PnS, Discrete Structures, AI Fluency, and Prompt Engineering? Your C++ and Python DSA checkboxes stay untouched.")) {
        saveProg({});
        syncProgressUI();
      }
    }
  });

  syncProgressUI();
})();
