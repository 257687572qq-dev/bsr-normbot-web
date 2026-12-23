// ==========================================================================
// BSR v3.0 Global Controller:
// - Hover-triggered Mega-Menu (Stripe / Figure AI style)
// - Mobile Drawer
// - Vercel-style Inline Web3Forms Email Inquiry Submission + Clipboard Copy
// - Persistent ZH / EN Language Switcher (syncs inner replay.html iframe!)
// ==========================================================================
(function initBsrSite() {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  // ---- 1. Hover Mega-Menu ----
  const header = $("#siteHeader");
  const megaPanel = $("#megaPanel");
  const megaBackdrop = $("#megaBackdrop");
  const navItems = $$(".nav-item[data-mega]");
  const megaBodies = $$(".mega-body[data-mega]");
  let closeTimer = null;

  function openMega(key) {
    clearTimeout(closeTimer);
    navItems.forEach(it => it.classList.toggle("open", it.dataset.mega === key));
    megaBodies.forEach(b => b.classList.toggle("active", b.dataset.mega === key));
    megaPanel?.classList.add("open");
    megaBackdrop?.classList.add("open");
  }
  function scheduleCloseMega() {
    clearTimeout(closeTimer);
    closeTimer = setTimeout(() => {
      navItems.forEach(it => it.classList.remove("open"));
      megaBodies.forEach(b => b.classList.remove("active"));
      megaPanel?.classList.remove("open");
      megaBackdrop?.classList.remove("open");
    }, 110);
  }

  navItems.forEach(it => {
    it.addEventListener("mouseenter", () => openMega(it.dataset.mega));
    it.addEventListener("mouseleave", scheduleCloseMega);
    const trig = $(".nav-trigger", it);
    trig?.addEventListener("focus", () => openMega(it.dataset.mega));
  });
  megaPanel?.addEventListener("mouseenter", () => clearTimeout(closeTimer));
  megaPanel?.addEventListener("mouseleave", scheduleCloseMega);
  megaBackdrop?.addEventListener("click", scheduleCloseMega);
  document.addEventListener("keydown", e => { if (e.key === "Escape") scheduleCloseMega(); });

  // ---- 2. Mobile Drawer ----
  const mobBtn = $("#mobileToggle");
  const mobDrawer = $("#mobileDrawer");
  mobBtn?.addEventListener("click", () => {
    const isOpen = mobDrawer?.classList.toggle("open");
    mobBtn.setAttribute("aria-expanded", String(!!isOpen));
  });
  $$("#mobileDrawer a").forEach(a => a.addEventListener("click", () => mobDrawer?.classList.remove("open")));

  // ---- 3. Toast & Copy Buttons ----
  let toastTimer = null;
  function showToast(msg) {
    const t = $("#toast");
    if (!t) return;
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove("show"), 2800);
  }

  $$("[data-copy]").forEach(btn => {
    btn.addEventListener("click", async () => {
      const val = btn.dataset.copy;
      const lang = document.documentElement.lang === "en" ? "en" : "zh";
      try {
        await navigator.clipboard.writeText(val);
        showToast((lang === "en" ? "Copied: " : "已复制：") + val);
      } catch {
        const ta = document.createElement("textarea");
        ta.value = val;
        ta.style.cssText = "position:fixed;opacity:0";
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); showToast((lang === "en" ? "Copied: " : "已复制：") + val); }
        catch { showToast(val); }
        document.body.removeChild(ta);
      }
    });
  });

  // ---- 4. Inline Web3Forms Email Submission (contact@bsr-robotics.com) ----
  const form = $("#inquiryForm");
  if (form) {
    form.addEventListener("submit", async e => {
      e.preventDefault();
      const lang = document.documentElement.lang === "en" ? "en" : "zh";
      const submitBtn = $("#submitInquiryBtn");
      const origTxt = submitBtn ? submitBtn.textContent : "";
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = lang === "en" ? "Sending..." : "正在发送...";
      }
      const fd = new FormData(form);
      const payload = {
        access_key: "1c064d34-8ec8-4236-ab0a-8d5c5d46aed9",
        subject: `[BSR 官网咨询] ${fd.get("scope") || "合作交流"} — ${fd.get("org") || fd.get("name")}`,
        from_name: "BSR 佰赛睿官网",
        name: fd.get("name"),
        organization: fd.get("org"),
        email: fd.get("email"),
        phone: fd.get("phone") || "未填写",
        scope: fd.get("scope"),
        message: fd.get("notes") || "（未填写补充说明）",
      };
      try {
        const res = await fetch("https://api.web3forms.com/submit", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(payload),
        });
        const data = await res.json();
        if (data && data.success) {
          form.reset();
          showToast(lang === "en"
            ? "Sent to contact@bsr-robotics.com — we will reply shortly."
            : "已成功发送至 contact@bsr-robotics.com，我们将尽快回复");
        } else {
          throw new Error(data?.message || "Submit failed");
        }
      } catch (err) {
        console.warn("Web3Forms error:", err);
        showToast(lang === "en"
          ? "Submission failed — please email contact@bsr-robotics.com directly."
          : "发送失败，请直接致信 contact@bsr-robotics.com");
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = origTxt;
        }
      }
    });
  }

  // ---- 5. Sync Replay Iframe Visibility & Bilingual ----
  const replayIfr = $("#motion");
  let replayVis = false;
  function syncReplayVis() {
    replayIfr?.contentWindow?.postMessage(replayVis && !document.hidden, "*");
  }
  if (replayIfr) {
    replayIfr.addEventListener("load", () => {
      syncReplayVis();
      const lang = localStorage.getItem("bsr_lang") === "en" ? "en" : "zh";
      replayIfr.contentWindow?.postMessage({ type: "bsr-set-lang", lang }, "*");
    });
    document.addEventListener("visibilitychange", syncReplayVis);
    new IntersectionObserver(([entry]) => {
      replayVis = entry.isIntersecting;
      syncReplayVis();
    }, { threshold: 0.02 }).observe(replayIfr);
  }

  // ---- 6. Persistent ZH / EN Language Switcher (data-zh / data-en) ----
  function applyLang(lang) {
    const isEn = lang === "en";
    localStorage.setItem("bsr_lang", isEn ? "en" : "zh");
    document.documentElement.lang = isEn ? "en" : "zh-CN";
    const tZh = document.body.dataset.titleZh || "佰赛睿";
    const tEn = document.body.dataset.titleEn || "BSR";
    document.title = isEn ? tEn : tZh;

    $$("[data-zh][data-en]").forEach(el => {
      const val = isEn ? el.dataset.en : el.dataset.zh;
      if (el.dataset.html === "1") el.innerHTML = val;
      else el.textContent = val;
    });
    $$("[data-ph-zh][data-ph-en]").forEach(el => {
      el.placeholder = isEn ? el.dataset.phEn : el.dataset.phZh;
    });
    $$(".lang-pill button").forEach(b => b.classList.toggle("active", b.dataset.lang === (isEn ? "en" : "zh")));
    replayIfr?.contentWindow?.postMessage({ type: "bsr-set-lang", lang: isEn ? "en" : "zh" }, "*");
    window.__bsrSetLabLang?.(isEn ? "en" : "zh");
  }

  $$(".lang-pill button").forEach(b => b.addEventListener("click", () => applyLang(b.dataset.lang)));
  const savedLang = localStorage.getItem("bsr_lang");
  if (savedLang === "en") applyLang("en");

  // ---- 7. Homepage Interactive Showcases + Top Nav Anchor Smooth Scroll & Scroll-Spy ----
  function activateTab(btnSel, paneSel, btnAttr, paneAttr, key) {
    if (!key) return;
    $$(btnSel).forEach(b => b.classList.toggle("active", b.getAttribute(btnAttr) === key));
    $$(paneSel).forEach(p => p.classList.toggle("active", p.getAttribute(paneAttr) === key));
  }
  function handleTabClick(e, btnSel, paneSel, btnAttr, paneAttr) {
    const btn = e.target.closest(btnSel);
    if (!btn) return;
    activateTab(btnSel, paneSel, btnAttr, paneAttr, btn.getAttribute(btnAttr));
  }

  document.addEventListener("click", e => {
    handleTabClick(e, "[data-pipe-tab]", "[data-pipe-pane]", "data-pipe-tab", "data-pipe-pane");
    handleTabClick(e, "[data-eval-tab]", "[data-eval-pane]", "data-eval-tab", "data-eval-pane");
    handleTabClick(e, "[data-case-tab]", "[data-case-pane]", "data-case-tab", "data-case-pane");

    const nmdsBtn = e.target.closest("[data-nmds-src]");
    if (nmdsBtn) {
      const nmdsStageImg = $("#nmdsStageImg");
      const nmdsStageBox = $("#nmdsStageBox");
      if (nmdsStageImg) {
        $$("[data-nmds-src]").forEach(b => b.classList.toggle("active", b === nmdsBtn));
        nmdsStageImg.src = nmdsBtn.dataset.nmdsSrc;
        nmdsStageImg.alt = nmdsBtn.textContent.trim();
        const isMult = nmdsBtn.dataset.blend === "1";
        nmdsStageImg.classList.toggle("is-multiply", isMult);
        nmdsStageBox?.classList.toggle("is-padded", isMult);
        nmdsStageBox?.classList.toggle("is-contain", !isMult);
      }
    }

    // Intercept same-page index anchors so top nav / Mega-Menu always smoothly scrolls cleanly on homepage
    const anchor = e.target.closest('a[href]');
    if (!anchor) return;
    if (anchor.dataset.jumpPipe) activateTab("[data-pipe-tab]", "[data-pipe-pane]", "data-pipe-tab", "data-pipe-pane", anchor.dataset.jumpPipe);
    if (anchor.dataset.jumpEval) activateTab("[data-eval-tab]", "[data-eval-pane]", "data-eval-tab", "data-eval-pane", anchor.dataset.jumpEval);
    if (anchor.dataset.jumpCase) activateTab("[data-case-tab]", "[data-case-pane]", "data-case-tab", "data-case-pane", anchor.dataset.jumpCase);

    const isHomePage = /(?:^|\/)(?:index\.html)?$/.test(location.pathname);
    if (!isHomePage) return;
    let url;
    try { url = new URL(anchor.href, location.href); } catch { return; }
    if (url.origin !== location.origin) return;
    const targetIsHome = /(?:^|\/)(?:index\.html)?$/.test(url.pathname);
    if (targetIsHome && url.hash) {
      const targetEl = document.querySelector(url.hash);
      if (targetEl) {
        e.preventDefault();
        scheduleCloseMega();
        mobDrawer?.classList.remove("open");
        targetEl.scrollIntoView({ behavior: "smooth", block: "start" });
        if (location.hash !== url.hash) history.pushState(null, "", url.hash);
      }
    }
  });

  // Scroll-Spy on homepage so top nav indicator tracks current visible section
  const isHomePage = /(?:^|\/)(?:index\.html)?$/.test(location.pathname);
  if (isHomePage) {
    const spyMap = [
      ["#lab", "testbed"],
      ["#pipeline", "pipeline"],
      ["#evaluation", "evaluation"],
      ["#services", "services"],
      ["#cases", "cases"],
      ["#solutions", "solutions"],
      ["#about", "about"],
    ];
    const navByMega = new Map(navItems.map(it => [it.dataset.mega, $(".nav-trigger", it)]));
    const setActiveSpy = key => {
      navByMega.forEach((trig, k) => trig?.classList.toggle("current", k === key));
    };
    const obs = new IntersectionObserver(entries => {
      let best = null;
      for (const en of entries) {
        if (en.isIntersecting && (!best || en.intersectionRatio > best.intersectionRatio)) best = en;
      }
      if (best) {
        const hit = spyMap.find(([sel]) => best.target.matches(sel));
        if (hit) setActiveSpy(hit[1]);
      }
    }, { rootMargin: "-25% 0px -55% 0px", threshold: [0.05, 0.25, 0.5] });
    spyMap.forEach(([sel]) => {
      const el = $(sel);
      if (el) obs.observe(el);
    });
  }
})();
