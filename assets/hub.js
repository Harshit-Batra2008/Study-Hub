/* Shared Study Hub runtime (vanilla JS, zero external deps).
 * Works on GitHub Pages (HTTPS) and offline via file:// (via window.__STUDY_HUB_DATA__ fallback).
 */
(() => {
  const PROG_KEY = "study-hub-progress-v1";
  const LIVE_HUB_URL = "https://claude.ai/artifact/3gUxktzkq7XfvtuBBe9BvW#8d6da757-50a2";
  const VALID_STATUS = new Set(["not-started", "in-progress", "completed"]);

  // ---------------- Theme toggle (preserves localStorage["color-scheme"]) ----------------
  const metaCS = document.querySelector('meta[name="color-scheme"]');
  const sysDark = () => window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  const applyScheme = (val) => {
    if (!metaCS) return;
    metaCS.content = val === "dark" || val === "light" ? val : "light dark";
  };

  document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!metaCS) return;
      const current = metaCS.content === "dark" ? "dark" : metaCS.content === "light" ? "light" : (sysDark() ? "dark" : "light");
      const target = current === "dark" ? "light" : "dark";
      const osScheme = sysDark() ? "dark" : "light";
      try {
        if (target === osScheme) {
          localStorage.removeItem("color-scheme");
          applyScheme(null);
        } else {
          localStorage.setItem("color-scheme", target);
          applyScheme(target);
        }
      } catch (_) {
        applyScheme(target);
      }
    });
  });

  window.addEventListener("storage", (e) => {
    if (e.key === "color-scheme") applyScheme(e.newValue);
    if (e.key === PROG_KEY) syncAllProgressUI();
  });

  // ---------------- Mobile navigation drawer ----------------
  const menuBtn = document.querySelector("[data-menu-toggle]");
  const mobileNav = document.querySelector("[data-mobile-nav]");
  if (menuBtn && mobileNav) {
    menuBtn.addEventListener("click", () => {
      const open = mobileNav.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    mobileNav.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        mobileNav.classList.remove("is-open");
        menuBtn.setAttribute("aria-expanded", "false");
      });
    });
  }

  // ---------------- Reveal answer buttons (for subject page quizzes) ----------------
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

  // ---------------- Copy code buttons (for subject pages) ----------------
  document.addEventListener("click", async (e) => {
    const btn = e.target.closest(".copy-btn");
    if (!btn) return;
    const wrap = btn.closest(".code-wrap");
    const code = wrap && wrap.querySelector("pre code");
    if (!code) return;
    const text = code.textContent;
    try {
      await navigator.clipboard.writeText(text);
    } catch (_) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    const orig = btn.textContent;
    btn.textContent = "Copied";
    setTimeout(() => { btn.textContent = orig; }, 1400);
  });

  // ---------------- Progress storage helpers ----------------
  const loadProgress = () => {
    try {
      const raw = JSON.parse(localStorage.getItem(PROG_KEY) || "{}");
      return raw && typeof raw === "object" ? raw : {};
    } catch (_) {
      return {};
    }
  };
  const saveProgress = (obj) => {
    try { localStorage.setItem(PROG_KEY, JSON.stringify(obj)); } catch (_) {}
  };
  const getStatus = (id, fallback = "not-started") => {
    const map = loadProgress();
    const v = map[id];
    return VALID_STATUS.has(v) ? v : (VALID_STATUS.has(fallback) ? fallback : "not-started");
  };
  const setStatus = (id, status) => {
    if (!VALID_STATUS.has(status)) return;
    const map = loadProgress();
    if (status === "not-started") delete map[id];
    else map[id] = status;
    saveProgress(map);
    syncAllProgressUI();
  };

  // Read existing Python DSA roadmap progress and C++ chapter progress (read-only)
  const readLegacyCounts = () => {
    let dsaDone = 0;
    try {
      const dsaObj = JSON.parse(localStorage.getItem("dsa-roadmap-done-v1") || "{}");
      if (dsaObj && typeof dsaObj === "object") dsaDone = Object.keys(dsaObj).length;
    } catch (_) {}
    let cppDone = 0;
    try {
      const arr = JSON.parse(localStorage.getItem("cpp_brocode_reviewed_v1") || "[]");
      if (Array.isArray(arr)) cppDone = arr.length;
    } catch (_) {}
    return { dsaDone, cppDone };
  };

  // ---------------- Helpers ----------------
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const basePrefix = document.body.dataset.root || "";
  const resolveUrl = (url) => {
    if (!url) return "#";
    if (/^https?:\/\//i.test(url)) return url;
    return basePrefix + url;
  };

  const priceLabel = (p) => {
    if (p === "free") return "Free";
    if (p === "freemium") return "Freemium";
    if (p === "paid") return "Paid";
    return p || "";
  };
  const diffLabel = (d) => d ? d.charAt(0).toUpperCase() + d.slice(1) : "";
  const typeLabel = (t) => t ? t.split(" ").map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(" ") : "";

  // ---------------- Resource card renderer ----------------
  const renderCard = (res) => {
    const st = getStatus(res.id, res.defaultStatus);
    const pCls = res.priority === "P0" ? "badge-p0" : res.priority === "P1" ? "badge-p1" : "badge-p2";
    const isExt = /^https?:\/\//i.test(res.url);
    const targetAttr = isExt ? ' target="_blank" rel="noopener noreferrer"' : "";
    const href = esc(resolveUrl(res.url));

    const extraParts = [];
    if (res.language) extraParts.push(`<div><strong>Language:</strong> ${esc(res.language)}</div>`);
    if (res.duration) extraParts.push(`<div><strong>Duration:</strong> ${esc(res.duration)}</div>`);
    if (res.certificate && res.certificate !== "none") extraParts.push(`<div><strong>Certificate:</strong> ${esc(res.certificate)}</div>`);
    if (res.certificate === "none") extraParts.push(`<div><strong>Certificate:</strong> None</div>`);
    if (res.verifiedNote) extraParts.push(`<div><strong>Note:</strong> ${esc(res.verifiedNote)}</div>`);

    const ctaText = res.internal
      ? "Open Notes"
      : res.type === "course" ? "Open Course"
      : res.type === "documentation" ? "Open Docs"
      : res.type === "book" ? "Read Book"
      : res.type === "video" ? "Watch Videos"
      : res.type === "tool" ? "Open Tool"
      : "Start Practice";

    return `
      <article class="res-card" data-res-id="${esc(res.id)}" data-priority="${esc(res.priority)}" data-status="${esc(st)}">
        <div class="res-top">
          <div>
            <h4 class="res-title"><a href="${href}"${targetAttr}>${esc(res.title)}</a></h4>
            <p class="res-provider">${esc(res.provider)} &middot; ${esc(res.subcategory)}</p>
          </div>
          <span class="badge ${pCls}">${esc(res.priority)}</span>
        </div>
        <p class="res-desc">${esc(res.description)}</p>
        <div class="res-tags">
          ${res.internal ? '<span class="badge badge-internal">Hosted on Study Hub</span>' : '<span class="badge badge-neutral">External</span>'}
          ${res.collegePriority ? '<span class="badge badge-college">College Priority</span>' : ""}
          <span class="badge badge-neutral">${esc(typeLabel(res.type))}</span>
          <span class="badge badge-neutral">${esc(diffLabel(res.difficulty))}</span>
          <span class="badge badge-neutral">${esc(priceLabel(res.price))}</span>
        </div>
        ${extraParts.length ? `<div class="res-extra">${extraParts.join("")}</div>` : ""}
        <div class="res-foot">
          <select class="status-select" data-status-select="${esc(res.id)}" data-val="${esc(st)}" aria-label="Learning status for ${esc(res.title)}">
            <option value="not-started"${st === "not-started" ? " selected" : ""}>Not started</option>
            <option value="in-progress"${st === "in-progress" ? " selected" : ""}>In progress</option>
            <option value="completed"${st === "completed" ? " selected" : ""}>Completed</option>
          </select>
          <a class="btn btn-sm${res.priority === "P0" ? " btn-primary" : ""}" href="${href}"${targetAttr}>${ctaText}${isExt ? " &#8599;" : ""}</a>
        </div>
      </article>
    `;
  };

  // Global status select handler
  document.addEventListener("change", (e) => {
    const sel = e.target.closest("[data-status-select]");
    if (!sel) return;
    setStatus(sel.dataset.statusSelect, sel.value);
  });

  // ---------------- Load resource catalog ----------------
  let catalog = [];
  const loadCatalog = async () => {
    if (location.protocol !== "file:") {
      try {
        const resp = await fetch(basePrefix + "data/resources.json", { cache: "no-cache" });
        if (resp.ok) {
          const json = await resp.json();
          if (json && Array.isArray(json.resources)) return json.resources;
        }
      } catch (_) {}
    }
    if (window.__STUDY_HUB_DATA__ && Array.isArray(window.__STUDY_HUB_DATA__.resources)) {
      return window.__STUDY_HUB_DATA__.resources;
    }
    return [];
  };

  // ---------------- Sync progress counters & cards ----------------
  const syncAllProgressUI = () => {
    const map = loadProgress();
    document.querySelectorAll("[data-status-select]").forEach((sel) => {
      const id = sel.dataset.statusSelect;
      const st = VALID_STATUS.has(map[id]) ? map[id] : "not-started";
      sel.value = st;
      sel.dataset.val = st;
      const card = sel.closest(".res-card");
      if (card) card.dataset.status = st;
    });

    if (!catalog.length) return;
    let done = 0, inprog = 0;
    catalog.forEach((r) => {
      const st = VALID_STATUS.has(map[r.id]) ? map[r.id] : "not-started";
      if (st === "completed") done++;
      else if (st === "in-progress") inprog++;
    });
    const total = catalog.length;
    const notStarted = Math.max(0, total - done - inprog);

    const setText = (sel, val) => document.querySelectorAll(sel).forEach((el) => { el.textContent = String(val); });
    setText("[data-prog-total]", total);
    setText("[data-prog-done]", done);
    setText("[data-prog-inprog]", inprog);
    setText("[data-prog-notstarted]", notStarted);

    const donePct = total ? (done / total) * 100 : 0;
    const progPct = total ? (inprog / total) * 100 : 0;
    document.querySelectorAll("[data-seg-done]").forEach((el) => { el.style.width = donePct.toFixed(1) + "%"; });
    document.querySelectorAll("[data-seg-inprog]").forEach((el) => { el.style.width = progPct.toFixed(1) + "%"; });

    const legacy = readLegacyCounts();
    setText("[data-legacy-dsa]", legacy.dsaDone);
    setText("[data-legacy-cpp]", legacy.cppDone);

    // If on library page with active status filter, re-run filter cleanly
    if (typeof window.__reapplyLibFilter === "function") window.__reapplyLibFilter();
  };

  // ---------------- Homepage P0 preview ----------------
  const renderHomeP0 = () => {
    const grid = document.querySelector("[data-home-p0]");
    if (!grid) return;
    const picks = [
      "int-cpp-brocode",
      "prog-learncpp",
      "int-dsa-hub",
      "prog-python-tutorial",
      "math-stat110",
      "math-mit-6042j",
      "dev-github-skills",
      "ai-claude-fluency",
      "ai-openai-foundations",
    ];
    const byId = Object.fromEntries(catalog.map((r) => [r.id, r]));
    const items = picks.map((id) => byId[id]).filter(Boolean);
    grid.innerHTML = items.map(renderCard).join("");
  };

  // ---------------- Subject page embedded resource grids ----------------
  const renderSubjectGrids = () => {
    document.querySelectorAll("[data-subject-cat]").forEach((el) => {
      const cat = el.dataset.subjectCat;
      const sub = el.dataset.subjectSub || "";
      const prio = el.dataset.subjectPrio || "";
      const items = catalog.filter((r) => {
        if (cat && r.category !== cat) return false;
        if (sub && r.subcategory.toLowerCase() !== sub.toLowerCase()) return false;
        if (prio && r.priority !== prio) return false;
        return true;
      });
      el.innerHTML = items.length ? items.map(renderCard).join("") : '<p class="empty-state">No resources listed for this slice yet.</p>';
    });
  };

  // ---------------- Full Library search & filters ----------------
  const initLibrary = () => {
    const root = document.querySelector("[data-library-root]");
    if (!root) return;

    const qEl = document.querySelector("[data-lib-search]");
    const fCat = document.querySelector("[data-lib-cat]");
    const fDiff = document.querySelector("[data-lib-diff]");
    const fType = document.querySelector("[data-lib-type]");
    const fPrice = document.querySelector("[data-lib-price]");
    const fPrio = document.querySelector("[data-lib-prio]");
    const fStatus = document.querySelector("[data-lib-status]");
    const fCount = document.querySelector("[data-lib-count]");
    const clearBtn = document.querySelector("[data-lib-clear]");
    const pills = Array.from(document.querySelectorAll("[data-cat-pill]"));

    const CAT_ORDER = [
      { key: "Programming Languages", desc: "C++, Python, C, and later-stage Java.", href: "subjects/programming.html" },
      { key: "DSA & Problem Solving", desc: "Existing Python DSA sites, algorithms courses, visualizers, and practice judges.", href: "subjects/dsa-overview.html" },
      { key: "Mathematics", desc: "Probability & Statistics and Discrete Math are college priorities.", href: "subjects/mathematics.html" },
      { key: "Developer Essentials", desc: "Git, GitHub, Linux, CLI, HTTP, APIs, debugging, testing, and CI/CD.", href: "subjects/developer-essentials.html" },
      { key: "AI Academy", desc: "Prompt engineering, AI fluency, context engineering, agents, and MCP.", href: "subjects/ai-academy.html" },
      { key: "Web Development", desc: "P2 later learning stage: HTML, CSS, JavaScript, React, backend, and SQL.", href: "subjects/web-development.html", collapse: true },
      { key: "Resources & Cheatsheets", desc: "Quick references, roadmaps, and cross-topic tools.", href: null },
    ];

    // Seed from URL query params
    const params = new URLSearchParams(location.search);
    if (params.get("q") && qEl) qEl.value = params.get("q");
    if (params.get("category") && fCat) fCat.value = params.get("category");
    if (params.get("priority") && fPrio) fPrio.value = params.get("priority");
    if (params.get("type") && fType) fType.value = params.get("type");
    if (params.get("status") && fStatus) fStatus.value = params.get("status");
    if (params.get("cheatsheet") === "1" && qEl && !qEl.value) qEl.dataset.onlyCheat = "1";

    const syncPills = () => {
      const active = fCat ? fCat.value : "";
      pills.forEach((p) => p.setAttribute("aria-pressed", String(p.dataset.catPill === active)));
    };

    const render = () => {
      const q = (qEl ? qEl.value : "").trim().toLowerCase();
      const onlyCheat = qEl && qEl.dataset.onlyCheat === "1" && !q;
      const cat = fCat ? fCat.value : "";
      const diff = fDiff ? fDiff.value : "";
      const type = fType ? fType.value : "";
      const price = fPrice ? fPrice.value : "";
      const prio = fPrio ? fPrio.value : "";
      const status = fStatus ? fStatus.value : "";
      const isFiltering = Boolean(q || onlyCheat || cat || diff || type || price || prio || status);

      const matched = catalog.filter((r) => {
        const st = getStatus(r.id, r.defaultStatus);
        if (onlyCheat && !r.cheatsheet) return false;
        if (cat && cat !== "Cheatsheets" && r.category !== cat) return false;
        if (cat === "Cheatsheets" && !r.cheatsheet) return false;
        if (diff && r.difficulty !== diff) return false;
        if (type && r.type !== type) return false;
        if (price && r.price !== price) return false;
        if (prio && r.priority !== prio) return false;
        if (status && st !== status) return false;
        if (q) {
          const hay = [r.title, r.provider, r.category, r.subcategory, r.type, r.language, r.description, r.priority].join(" ").toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      if (fCount) {
        fCount.textContent = `Showing ${matched.length} of ${catalog.length} resources` + (onlyCheat ? " (cheatsheets & references)" : "");
      }
      syncPills();

      if (!matched.length) {
        root.innerHTML = '<div class="empty-state"><p style="margin:0 0 8px">No resources match the current search or filters.</p><button type="button" class="btn btn-sm" id="inline-clear">Clear filters</button></div>';
        const ic = document.getElementById("inline-clear");
        if (ic) ic.addEventListener("click", clearAll);
        return;
      }

      const groupedHtml = [];
      for (const grp of CAT_ORDER) {
        const items = matched.filter((r) => r.category === grp.key);
        if (!items.length) continue;
        // Sort P0 -> P1 -> P2, internal first within same priority
        const pRank = { P0: 0, P1: 1, P2: 2 };
        items.sort((a, b) => (pRank[a.priority] - pRank[b.priority]) || (Number(b.internal) - Number(a.internal)));
        const gridHtml = `<div class="res-grid">${items.map(renderCard).join("")}</div>`;
        const subLink = grp.href ? `<a class="btn btn-sm btn-ghost" href="${esc(grp.href)}">Open Subject Guide &rarr;</a>` : "";

        if (grp.collapse && !isFiltering) {
          groupedHtml.push(`
            <div class="cat-group">
              <details class="stage-collapse">
                <summary>
                  <span>${esc(grp.key)} <span class="badge badge-p2" style="margin-left:6px">P2 Learn Later</span></span>
                  <span style="display:inline-flex;align-items:center;gap:10px;font-size:12.5px;color:var(--text-muted)">${items.length} resources <span class="chev" aria-hidden="true"></span></span>
                </summary>
                <p class="section-desc" style="margin:0 0 14px">${esc(grp.desc)} ${subLink}</p>
                ${gridHtml}
              </details>
            </div>
          `);
        } else {
          groupedHtml.push(`
            <div class="cat-group">
              <div class="cat-group-head">
                <div>
                  <h3>${esc(grp.key)}</h3>
                  <p class="section-desc" style="margin:3px 0 0">${esc(grp.desc)}</p>
                </div>
                <div style="display:flex;align-items:center;gap:10px">
                  ${subLink}
                  <span class="cat-group-count">${items.length}</span>
                </div>
              </div>
              ${gridHtml}
            </div>
          `);
        }
      }
      root.innerHTML = groupedHtml.join("");
    };

    const clearAll = () => {
      if (qEl) { qEl.value = ""; delete qEl.dataset.onlyCheat; }
      [fCat, fDiff, fType, fPrice, fPrio, fStatus].forEach((el) => { if (el) el.value = ""; });
      if (history.replaceState) history.replaceState(null, "", location.pathname);
      render();
    };

    window.__reapplyLibFilter = () => {
      // Only re-render if filtering by status so dropdown interaction doesn't steal focus
      if (fStatus && fStatus.value) render();
    };

    if (qEl) qEl.addEventListener("input", () => { delete qEl.dataset.onlyCheat; render(); });
    [fCat, fDiff, fType, fPrice, fPrio, fStatus].forEach((el) => { if (el) el.addEventListener("change", render); });
    if (clearBtn) clearBtn.addEventListener("click", clearAll);
    pills.forEach((p) => {
      p.addEventListener("click", () => {
        if (fCat) fCat.value = p.dataset.catPill;
        if (qEl) delete qEl.dataset.onlyCheat;
        render();
      });
    });

    render();
  };

  // ---------------- Progress Export & Reset ----------------
  document.addEventListener("click", (e) => {
    if (e.target.closest("[data-export-progress]")) {
      const data = {
        exportedAt: new Date().toISOString(),
        hubProgress: loadProgress(),
        legacyDsaRoadmap: (() => { try { return JSON.parse(localStorage.getItem("dsa-roadmap-done-v1") || "{}"); } catch (_) { return {}; } })(),
      };
      const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "study-hub-progress.json";
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    }
    if (e.target.closest("[data-reset-progress]")) {
      if (window.confirm("Reset Study Hub resource statuses on this browser? Existing Python DSA roadmap and C++ chapter checkboxes are NOT cleared.")) {
        saveProgress({});
        syncAllProgressUI();
      }
    }
  });

  // Expose live hub constant for sanity checks
  window.__LIVE_HUB_URL__ = LIVE_HUB_URL;

  // ---------------- Init ----------------
  loadCatalog().then((items) => {
    catalog = items;
    renderHomeP0();
    renderSubjectGrids();
    initLibrary();
    syncAllProgressUI();
  });
})();
