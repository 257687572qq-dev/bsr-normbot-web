// ==========================================================================
// BSR v4.0 Global Interaction & Motion Controller
// - Stripe-style morphing floating popover (80ms enter / 160ms leave / keyboard)
// - Header scroll border fade (>8px) + 5-item Scroll-Spy + Subpage sticky TOC
// - Sliding tab indicators + smooth height transitions + KPI count-up
// - Scroll reveal (.reveal) + Lazy-loaded offscreen-paused Replay iframe
// - Inline blur-validated Web3Forms inquiry form + SVG copy checkmark feedback
// - Smooth bilingual switcher (localStorage persisted)
// ==========================================================================
(function initBsrSite() {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");

  // ---- 1. Header Scroll Hairline ----
  const header = $("#siteHeader");
  function syncHeaderBorder() {
    header?.classList.toggle("scrolled", window.scrollY > 8);
  }
  syncHeaderBorder();
  addEventListener("scroll", syncHeaderBorder, { passive: true });

  // ---- 2. Stripe-Style Morphing Floating Popover ----
  const megaPanel = $("#megaPanel");
  const navItems = $$(".nav-item[data-mega]");
  const megaBodies = $$(".mega-body[data-mega]");
  let openTimer = null;
  let closeTimer = null;
  let activeKey = null;

  // Full-width sheet: no positioning needed
  function positionPopover() {}

  function showPopover(key) {
    clearTimeout(closeTimer);
    clearTimeout(openTimer);
    activeKey = key;
    navItems.forEach(it => it.classList.toggle("open", it.dataset.mega === key));
    megaBodies.forEach(b => b.classList.toggle("active", b.dataset.mega === key));
    positionPopover(key);
    megaPanel?.classList.add("open");
    document.body.classList.add("mega-open");
  }

  function closePopoverNow() {
    clearTimeout(openTimer);
    clearTimeout(closeTimer);
    activeKey = null;
    navItems.forEach(it => it.classList.remove("open"));
    megaBodies.forEach(b => b.classList.remove("active"));
    megaPanel?.classList.remove("open");
    document.body.classList.remove("mega-open");
  }

  function scheduleOpen(key) {
    clearTimeout(closeTimer);
    if (activeKey) {
      // Already open -> morph immediately across nav items
      showPopover(key);
      return;
    }
    clearTimeout(openTimer);
    openTimer = setTimeout(() => showPopover(key), 80);
  }

  function scheduleClose() {
    clearTimeout(openTimer);
    clearTimeout(closeTimer);
    closeTimer = setTimeout(closePopoverNow, 160);
  }

  navItems.forEach(it => {
    const key = it.dataset.mega;
    it.addEventListener("mouseenter", () => scheduleOpen(key));
    it.addEventListener("mouseleave", scheduleClose);
    const trig = $(".nav-trigger", it);
    trig?.addEventListener("keydown", e => {
      if (e.key === "ArrowDown" || (e.key === "Enter" && activeKey !== key)) {
        e.preventDefault();
        showPopover(key);
        const firstLink = megaPanel?.querySelector(`.mega-body[data-mega="${key}"] a`);
        firstLink?.focus();
      }
    });
  });

  megaPanel?.addEventListener("mouseenter", () => clearTimeout(closeTimer));
  $(".nav-scrim")?.addEventListener("click", closePopoverNow);
  megaPanel?.addEventListener("mouseleave", scheduleClose);
  addEventListener("resize", () => { if (activeKey) positionPopover(activeKey); });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && activeKey) {
      const k = activeKey;
      closePopoverNow();
      navItems.find(it => it.dataset.mega === k)?.querySelector(".nav-trigger")?.focus();
    }
  });

  // ---- 3. Mobile Full-Screen Drawer + Accordion ----
  const mobBtn = $("#mobileToggle");
  const mobDrawer = $("#mobileDrawer");
  function setDrawer(open) {
    mobDrawer?.classList.toggle("open", open);
    mobBtn?.setAttribute("aria-expanded", String(open));
    document.body.classList.toggle("drawer-open", open);
  }
  mobBtn?.addEventListener("click", () => setDrawer(!mobDrawer?.classList.contains("open")));
  $$(".mob-group-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      const grp = btn.closest(".mob-group");
      grp?.classList.toggle("expanded");
    });
  });
  $$("#mobileDrawer a").forEach(a => a.addEventListener("click", () => setDrawer(false)));

  // ---- 4. Toast & SVG Copy Checkmark Feedback ----
  let toastTimer = null;
  function showToast(msg, ms = 1800) {
    const t = $("#toast");
    if (!t) return;
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove("show"), ms);
  }

  const ICO_COPY = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
  const ICO_CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 13l4 4L19 7"/></svg>';

  $$("[data-copy]").forEach(btn => {
    btn.addEventListener("click", async () => {
      const val = btn.dataset.copy;
      const isEn = document.documentElement.lang === "en";
      let ok = false;
      try {
        await navigator.clipboard.writeText(val);
        ok = true;
      } catch {
        const ta = document.createElement("textarea");
        ta.value = val;
        ta.style.cssText = "position:fixed;opacity:0";
        document.body.appendChild(ta);
        ta.select();
        try { ok = document.execCommand("copy"); } catch {}
        document.body.removeChild(ta);
      }
      if (ok) {
        btn.classList.add("copied");
        btn.innerHTML = ICO_CHECK;
        showToast(isEn ? "Copied" : "已复制", 1600);
        setTimeout(() => {
          btn.classList.remove("copied");
          btn.innerHTML = ICO_COPY;
        }, 1200);
      }
    });
  });

  // ---- 5. Inline Contact Form: Blur Validation, Auto-Grow Textarea, Spinner & In-Place Success ----
  const form = $("#inquiryForm");
  if (form) {
    const errBanner = $("#formErrBanner");
    const successBox = $("#formSuccess");
    const notesTa = $("#fNotes");

    if (notesTa) {
      notesTa.addEventListener("input", () => {
        notesTa.style.height = "auto";
        notesTa.style.height = Math.max(132, notesTa.scrollHeight) + "px";
      });
    }

    function validateField(el) {
      const field = el.closest(".field");
      if (!field) return true;
      const errEl = field.querySelector(".field-error");
      const isEn = document.documentElement.lang === "en";
      let msg = "";
      const val = el.value.trim();
      if (el.hasAttribute("required") && !val) {
        msg = isEn ? "This field is required." : "请填写此项。";
      } else if (el.type === "email" && val && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val)) {
        msg = isEn ? "Please enter a valid work email." : "请输入有效的邮箱地址。";
      }
      field.classList.toggle("has-error", !!msg);
      if (errEl) errEl.textContent = msg;
      return !msg;
    }

    $$("input, select, textarea", form).forEach(el => {
      el.addEventListener("blur", () => validateField(el));
      el.addEventListener("input", () => {
        if (el.closest(".field")?.classList.contains("has-error")) validateField(el);
      });
    });

    form.addEventListener("submit", async e => {
      e.preventDefault();
      const isEn = document.documentElement.lang === "en";
      errBanner?.classList.remove("show");

      const fields = $$("input[required], select[required], textarea[required], input[type='email']", form);
      let firstBad = null;
      fields.forEach(el => {
        if (!validateField(el) && !firstBad) firstBad = el;
      });
      if (firstBad) {
        firstBad.focus();
        return;
      }

      const submitBtn = $("#submitInquiryBtn");
      const origHtml = submitBtn ? submitBtn.innerHTML : "";
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = `<span class="btn-spinner" aria-hidden="true"></span><span>${isEn ? "Sending..." : "发送中…"}</span>`;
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
          form.style.display = "none";
          successBox?.classList.add("show");
        } else {
          throw new Error(data?.message || "Submit failed");
        }
      } catch (err) {
        console.warn("Web3Forms error:", err);
        if (errBanner) {
          errBanner.textContent = isEn
            ? "Submission failed — please retry or email contact@bsr-robotics.com."
            : "发送失败，请重试或直接致信 contact@bsr-robotics.com。";
          errBanner.classList.add("show");
        }
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = origHtml;
        }
      }
    });
  }

  // ---- 6. Lazy-Load Replay Iframe & Pause Offscreen ----
  const replayIfr = $("#motion");
  let replayVis = false;
  function syncReplayVis() {
    if (!replayIfr || !replayIfr.getAttribute("src")) return;
    replayIfr.contentWindow?.postMessage(replayVis && !document.hidden, "*");
  }
  if (replayIfr) {
    replayIfr.addEventListener("load", () => {
      syncReplayVis();
      const lang = localStorage.getItem("bsr_lang") === "en" ? "en" : "zh";
      replayIfr.contentWindow?.postMessage({ type: "bsr-set-lang", lang }, "*");
    });
    document.addEventListener("visibilitychange", syncReplayVis);

    // Lazy load when within 1 viewport of screen
    if (replayIfr.dataset.src && !replayIfr.getAttribute("src")) {
      const lazyObs = new IntersectionObserver(([entry]) => {
        if (entry.isIntersecting) {
          replayIfr.src = replayIfr.dataset.src;
          lazyObs.disconnect();
        }
      }, { rootMargin: "100% 0px" });
      lazyObs.observe(replayIfr);
    }

    // Play/pause strictly based on visibility
    new IntersectionObserver(([entry]) => {
      replayVis = entry.isIntersecting;
      syncReplayVis();
    }, { threshold: 0.02 }).observe(replayIfr);
  }

  // ---- 7. Sliding Tab Indicators & Smooth Height Transitions ----
  function moveHorizontalSlider(container, activeBtn, slider) {
    if (!container || !activeBtn || !slider) return;
    slider.style.width = activeBtn.offsetWidth + "px";
    slider.style.transform = `translate3d(${activeBtn.offsetLeft}px, 0, 0)`;
  }

  function moveEvalIndicator(activeBtn) {
    const ind = $("#evalIndicator");
    if (!ind || !activeBtn) return;
    ind.style.height = activeBtn.offsetHeight + "px";
    ind.style.transform = `translate3d(0, ${activeBtn.offsetTop}px, 0)`;
  }

  function animateEvalBar(pane) {
    if (!pane) return;
    const bar = pane.querySelector(".eval-bar-fill[data-pct]");
    if (!bar) return;
    const pct = bar.dataset.pct;
    if (reducedMotion.matches) {
      bar.style.width = pct;
      return;
    }
    bar.style.transition = "none";
    bar.style.width = "0%";
    void bar.offsetWidth;
    bar.style.transition = "";
    bar.style.width = pct;
  }

  function switchTabGroup(stageEl, btnSel, paneSel, btnAttr, paneAttr, key, onAfter) {
    if (!key) return;
    const prevH = stageEl ? stageEl.offsetHeight : 0;
    let activeBtn = null;
    let activePane = null;

    $$(btnSel).forEach(b => {
      const on = b.getAttribute(btnAttr) === key;
      b.classList.toggle("active", on);
      b.setAttribute("aria-selected", String(on));
      if (on) activeBtn = b;
    });
    $$(paneSel).forEach(p => {
      const on = p.getAttribute(paneAttr) === key;
      p.classList.toggle("active", on);
      if (on) activePane = p;
    });

    if (stageEl && prevH > 0 && !reducedMotion.matches) {
      stageEl.style.height = prevH + "px";
      requestAnimationFrame(() => {
        const nextH = stageEl.scrollHeight;
        stageEl.style.height = nextH + "px";
        setTimeout(() => { stageEl.style.height = ""; }, 340);
      });
    }
    if (onAfter) onAfter(activeBtn, activePane);
  }

  function syncAllSliders() {
    const pTabs = $("#pipeTabs");
    moveHorizontalSlider(pTabs, pTabs?.querySelector(".pill-tab.active"), $("#pipeSlider"));
    const cTabs = $("#caseTabs");
    moveHorizontalSlider(cTabs, cTabs?.querySelector(".case-tab.active"), $("#caseLine"));
    moveEvalIndicator($(".eval-tab.active"));
  }
  requestAnimationFrame(syncAllSliders);
  addEventListener("resize", () => requestAnimationFrame(syncAllSliders));
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(() => requestAnimationFrame(syncAllSliders));
  }

  // Initial eval bar fill
  animateEvalBar($(".eval-pane.active"));

  // Eval vertical keyboard arrows ↑/↓
  const evalNav = $(".eval-nav");
  evalNav?.addEventListener("keydown", e => {
    if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
    const tabs = $$(".eval-tab", evalNav);
    const idx = tabs.indexOf(document.activeElement);
    if (idx < 0) return;
    e.preventDefault();
    const next = tabs[(idx + (e.key === "ArrowDown" ? 1 : tabs.length - 1)) % tabs.length];
    next.focus();
    next.click();
  });

  // Delegated clicks for tabs, NMDS thumbnails & smooth anchor routing
  document.addEventListener("click", e => {
    const pBtn = e.target.closest("[data-pipe-tab]");
    if (pBtn) {
      switchTabGroup($("#pipeStage"), "[data-pipe-tab]", "[data-pipe-pane]", "data-pipe-tab", "data-pipe-pane", pBtn.dataset.pipeTab, btn => {
        moveHorizontalSlider($("#pipeTabs"), btn, $("#pipeSlider"));
      });
    }

    const eBtn = e.target.closest("[data-eval-tab]");
    if (eBtn) {
      switchTabGroup(null, "[data-eval-tab]", "[data-eval-pane]", "data-eval-tab", "data-eval-pane", eBtn.dataset.evalTab, (btn, pane) => {
        moveEvalIndicator(btn);
        animateEvalBar(pane);
      });
    }

    const cBtn = e.target.closest("[data-case-tab]");
    if (cBtn) {
      switchTabGroup($("#caseStage"), "[data-case-tab]", "[data-case-pane]", "data-case-tab", "data-case-pane", cBtn.dataset.caseTab, btn => {
        moveHorizontalSlider($("#caseTabs"), btn, $("#caseLine"));
      });
    }

    // NMDS 4-Thumbnail Gallery Switcher (300ms crossfade + 1.01 -> 1 scale)
    const nmdsBtn = e.target.closest("[data-nmds-src]");
    if (nmdsBtn) {
      const img = $("#nmdsStageImg");
      const box = $("#nmdsStageBox");
      if (img) {
        $$("[data-nmds-src]").forEach(b => b.classList.toggle("active", b === nmdsBtn));
        const isCutout = nmdsBtn.dataset.cutout === "1";
        const isUi = nmdsBtn.dataset.ui === "1";
        const swap = () => {
          img.src = nmdsBtn.dataset.nmdsSrc;
          img.alt = nmdsBtn.dataset.alt || nmdsBtn.textContent.trim();
          box?.classList.toggle("is-studio", isCutout);
          img.classList.toggle("is-cutout", isCutout);
          img.classList.toggle("is-crop-ui", isUi);
          requestAnimationFrame(() => img.classList.remove("is-swapping"));
        };
        if (reducedMotion.matches) {
          swap();
        } else {
          img.classList.add("is-swapping");
          setTimeout(swap, 140);
        }
      }
    }

    // Same-page smooth anchor routing & popover jump hooks
    const anchor = e.target.closest("a[href]");
    if (!anchor) return;
    if (anchor.dataset.jumpPipe) {
      switchTabGroup($("#pipeStage"), "[data-pipe-tab]", "[data-pipe-pane]", "data-pipe-tab", "data-pipe-pane", anchor.dataset.jumpPipe, btn => moveHorizontalSlider($("#pipeTabs"), btn, $("#pipeSlider")));
    }
    if (anchor.dataset.jumpEval) {
      switchTabGroup(null, "[data-eval-tab]", "[data-eval-pane]", "data-eval-tab", "data-eval-pane", anchor.dataset.jumpEval, (btn, pane) => { moveEvalIndicator(btn); animateEvalBar(pane); });
    }
    if (anchor.dataset.jumpCase) {
      switchTabGroup($("#caseStage"), "[data-case-tab]", "[data-case-pane]", "data-case-tab", "data-case-pane", anchor.dataset.jumpCase, btn => moveHorizontalSlider($("#caseTabs"), btn, $("#caseLine")));
    }

    let url;
    try { url = new URL(anchor.href, location.href); } catch { return; }
    if (url.origin !== location.origin) return;
    const samePath = url.pathname.replace(/index\.html$/, "") === location.pathname.replace(/index\.html$/, "");
    if (samePath && url.hash) {
      const targetEl = document.querySelector(url.hash);
      if (targetEl) {
        e.preventDefault();
        closePopoverNow();
        setDrawer(false);
        targetEl.scrollIntoView({ behavior: reducedMotion.matches ? "instant" : "smooth", block: "start" });
        if (location.hash !== url.hash) history.pushState(null, "", url.hash);
      }
    }
  });

  // ---- 8. Smooth Bilingual Switcher (100ms fade-out -> swap -> 160ms fade-in) ----
  function applyLangImmediate(lang) {
    const isEn = lang === "en";
    localStorage.setItem("bsr_lang", isEn ? "en" : "zh");
    document.documentElement.lang = isEn ? "en" : "zh-CN";
    document.title = isEn ? (document.body.dataset.titleEn || "BSR") : (document.body.dataset.titleZh || "佰赛睿");

    $$("[data-zh][data-en]").forEach(el => {
      const val = isEn ? el.dataset.en : el.dataset.zh;
      if (el.dataset.html === "1") el.innerHTML = val;
      else el.textContent = val;
    });
    $$("[data-ph-zh][data-ph-en]").forEach(el => {
      el.placeholder = isEn ? el.dataset.phEn : el.dataset.phZh;
    });
    $$("[data-aria-zh][data-aria-en]").forEach(el => {
      const lbl = isEn ? el.dataset.ariaEn : el.dataset.ariaZh;
      el.setAttribute("aria-label", lbl);
      el.setAttribute("title", lbl);
    });
    $$(".lang-pill button").forEach(b => b.classList.toggle("active", b.dataset.lang === (isEn ? "en" : "zh")));
    replayIfr?.contentWindow?.postMessage({ type: "bsr-set-lang", lang: isEn ? "en" : "zh" }, "*");
    window.__bsrSetLabLang?.(isEn ? "en" : "zh");
    requestAnimationFrame(syncAllSliders);
  }

  function applyLang(lang, smooth = true) {
    const main = $("main");
    if (!smooth || !main || reducedMotion.matches) {
      applyLangImmediate(lang);
      return;
    }
    main.style.transition = "opacity 0.1s ease";
    main.style.opacity = "0.25";
    setTimeout(() => {
      applyLangImmediate(lang);
      main.style.transition = "opacity 0.16s ease";
      main.style.opacity = "1";
    }, 100);
  }

  $$(".lang-pill button").forEach(b => b.addEventListener("click", () => {
    const next = b.dataset.lang;
    const cur = document.documentElement.lang === "en" ? "en" : "zh";
    if (next !== cur) applyLang(next, true);
  }));
  if (localStorage.getItem("bsr_lang") === "en") applyLang("en", false);

  // ---- 9. Scroll Reveal (Immediate fallback so no section ever stays invisible) + KPI Count-Up ----
  const reveals = $$(".reveal");
  if (reveals.length && !reducedMotion.matches) {
    const revealIfNear = () => {
      const vh = window.innerHeight || 900;
      reveals.forEach(el => {
        if (el.classList.contains("in")) return;
        const r = el.getBoundingClientRect();
        if (r.top < vh * 1.15) el.classList.add("in");
      });
    };
    const revObs = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (en.isIntersecting) {
          en.target.classList.add("in");
          revObs.unobserve(en.target);
        }
      });
    }, { rootMargin: "120px 0px 120px 0px", threshold: 0.01 });
    reveals.forEach(el => revObs.observe(el));
    revealIfNear();
    addEventListener("scroll", revealIfNear, { passive: true });
  } else {
    reveals.forEach(el => el.classList.add("in"));
  }

  // KPI Count-Up (800ms ease-out, plays once)
  const countEls = $$("[data-count-to]");
  if (countEls.length) {
    const runCount = el => {
      const target = parseInt(el.dataset.countTo, 10);
      const suffix = el.dataset.countSuffix || "";
      if (reducedMotion.matches || isNaN(target)) {
        el.textContent = target + suffix;
        return;
      }
      const start = performance.now();
      const dur = 800;
      function step(now) {
        const p = Math.min(1, (now - start) / dur);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * eased) + suffix;
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    };
    const cObs = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (en.isIntersecting) {
          runCount(en.target);
          cObs.unobserve(en.target);
        }
      });
    }, { threshold: 0.35 });
    countEls.forEach(el => cObs.observe(el));
  }

  // ---- 10. Active State & Sticky Subpage TOC ----
  const isHomePage = /(?:^|\/)(?:index\.html)?$/.test(location.pathname);
  if (isHomePage) {
    const lrdtTrig = navItems.find(it => it.dataset.mega === "lrdt")?.querySelector(".nav-trigger");
    if (lrdtTrig) lrdtTrig.classList.add("current");
  }

  const subLinks = $$(".sub-nav-inner a[href^='#']");
  if (subLinks.length) {
    const targets = subLinks.map(a => [a, $(a.getAttribute("href"))]).filter(([, el]) => !!el);
    const updateSubSpy = () => {
      const probeY = 160;
      let current = targets[0]?.[0];
      for (const [a, el] of targets) {
        if (el.getBoundingClientRect().top <= probeY) current = a;
      }
      subLinks.forEach(a => a.classList.toggle("active", a === current));
    };
    addEventListener("scroll", updateSubSpy, { passive: true });
    updateSubSpy();
  }

  // ---- 11. Motion System v5 (transform-only, images never fade) ----
  (function initMotion() {
    if (reducedMotion.matches) return;
    const root = document.documentElement;
    const clamp01 = v => Math.max(0, Math.min(1, v));
    root.classList.add("js-motion");

    const mark = (sel, type, step = 0, base = 0, cap = 6) => {
      $$(sel).forEach(el => {
        if (el.dataset.m || el.closest("#lab, .mega-panel, .mobile-drawer")) return;
        el.dataset.m = type;
        let d = base;
        if (step && el.parentElement) {
          const sibs = Array.from(el.parentElement.children).filter(c => c.matches(sel));
          d += Math.min(sibs.indexOf(el), cap) * step;
        }
        if (d) el.style.setProperty("--d", d);
      });
    };

    // Headlines first, supporting copy 120ms later
    mark(".section-head h2, .page-hero h1, .nmds-soon-inner h1, .about-copy h2, .contact-grid h2, .pipe-col-title", "rise");
    mark(".section-head .head-aside, .section-head.is-center p, .page-hero .lead, .nmds-soon-inner .lead, .about-copy > p, .contact-grid .lead, .nmds-soon-badge", "rise", 0, 120);
    mark(".eval-kpi", "rise", 110);
    // Blocks lift with stagger
    mark(".pillar-tile", "lift", 110);
    mark(".svc-card", "lift", 110);
    mark(".zone-card", "lift", 70);
    mark(".card:not(.zone-card)", "lift", 90);
    mark(".about-row, .contact-line", "lift", 70);
    mark(".editorial-col, .pipe-node, .nmds-soon-facts > div", "lift", 80);
    $$(".pipe-col").forEach((col, ci) => {
      $$(".pipe-list li", col).forEach((li, i) => {
        li.dataset.m = "lift";
        li.style.setProperty("--d", ci * 90 + i * 45);
      });
    });
    // Media curtains
    mark(".pillar-media, .svc-media:not(.svc-media-typo), .about-media, .testbed-hero-media, .zone-media, .split-media", "media");
    $$(".pillar-tile").forEach((tile, i) => tile.querySelector('[data-m="media"]')?.style.setProperty("--d", 120 + i * 110));

    const pending = new Set($$("[data-m]"));
    const reveal = el => { el.classList.add("is-in"); pending.delete(el); };
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => { if (en.isIntersecting) { reveal(en.target); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.01 });
    pending.forEach(el => {
      if (el.getBoundingClientRect().bottom < 0) reveal(el);
      else io.observe(el);
    });

    // Pointer spotlight
    if (matchMedia("(hover: hover)").matches) {
      $$(".pillar-tile, .svc-card, .card").forEach(el => {
        el.classList.add("has-glow");
        el.addEventListener("pointermove", e => {
          const r = el.getBoundingClientRect();
          el.style.setProperty("--gx", (e.clientX - r.left).toFixed(0) + "px");
          el.style.setProperty("--gy", (e.clientY - r.top).toFixed(0) + "px");
        }, { passive: true });
      });
    }

    // Scroll-linked frame loop
    const lab = $("#lab");
    const replay = $(".replay-wrap");
    const statement = $(".section-head.is-center h2");
    const parallax = $$('[data-m="media"] img');
    let ticking = false;
    function frame() {
      ticking = false;
      const vh = window.innerHeight || 900;
      const sy = window.scrollY;
      const docH = root.scrollHeight - vh;
      root.style.setProperty("--page-p", docH > 0 ? clamp01(sy / docH).toFixed(4) : "0");
      if (lab) {
        const p = clamp01(sy / Math.max(1, lab.offsetHeight * 0.7));
        lab.style.setProperty("--hero-p", p.toFixed(4));
        lab.style.setProperty("--hero-fade", clamp01(1 - p * 1.25).toFixed(4));
        lab.style.setProperty("--hero-dock", clamp01(1 - p * 2).toFixed(4));
      }
      if (replay) {
        const r = replay.getBoundingClientRect();
        replay.style.setProperty("--rz", clamp01((vh - r.top) / (vh * 0.65)).toFixed(4));
      }
      if (statement) {
        const r = statement.getBoundingClientRect();
        statement.style.setProperty("--fill", clamp01((vh * 0.8 - r.top) / (vh * 0.4)).toFixed(4));
      }
      for (const img of parallax) {
        const box = img.parentElement.getBoundingClientRect();
        if (box.bottom < -60 || box.top > vh + 60) continue;
        const c = (box.top + box.height / 2 - vh / 2) / vh;
        img.style.setProperty("--py", (Math.max(-1, Math.min(1, c)) * -22).toFixed(1) + "px");
      }
      if (pending.size) pending.forEach(el => { if (el.getBoundingClientRect().bottom < 0) reveal(el); });
    }
    const request = () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } };
    addEventListener("scroll", request, { passive: true });
    addEventListener("resize", request);
    frame();
  })();

  /* ---------- 12. Zero-Friction Copy Helper for Repo Tree ---------- */
  (function initPipelineUI() {
    const copyBtn = $("#copyRepoTree");
    const treeCode = $("#repoTreeCode");
    if (copyBtn && treeCode) {
      copyBtn.addEventListener("click", () => {
        const text = treeCode.textContent || "";
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(() => {
            showToast(document.documentElement.lang === "en" ? "Repository tree copied" : "已复制仓库目录结构");
          }).catch(() => {});
        }
      });
    }
  })();

  /* ---------- 13. Back-to-Top Floating Button w/ Progress Ring & Footer Clearance ---------- */
  (function initBackToTop() {
    const btn = $("#backToTop");
    const prog = $("#bttProgress");
    const footer = $(".site-footer");
    const labEl = $("#lab");
    if (!btn) return;
    const CIRC = 2 * Math.PI * 20;
    if (prog) {
      prog.style.strokeDasharray = `${CIRC.toFixed(2)}`;
      prog.style.strokeDashoffset = `${CIRC.toFixed(2)}`;
    }
    let ticking = false;
    function updateBtt() {
      ticking = false;
      const sy = window.scrollY || 0;
      const vh = window.innerHeight || 900;
      const docH = Math.max(1, document.documentElement.scrollHeight - vh);
      const ratio = Math.max(0, Math.min(1, sy / docH));
      if (prog) prog.style.strokeDashoffset = (CIRC * (1 - ratio)).toFixed(2);
      const minScroll = labEl ? Math.max(420, labEl.offsetHeight * 0.78) : 420;
      const show = sy >= minScroll;
      btn.classList.toggle("is-visible", show);
      if (footer) {
        const fr = footer.getBoundingClientRect();
        const overlap = Math.max(0, vh - fr.bottom + 54);
        btn.style.setProperty("--btt-lift", overlap > 0 ? `${Math.round(overlap)}px` : "0px");
      }
    }
    btn.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: reducedMotion.matches ? "instant" : "smooth" });
    });
    const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(updateBtt); } };
    addEventListener("scroll", req, { passive: true });
    addEventListener("resize", req);
    updateBtt();
  })();
})();
