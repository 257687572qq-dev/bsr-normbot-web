# -*- coding: utf-8 -*-
"""
BSR Intelligence Flagship Website Builder (v4.0)
Generates 8 cohesive pages from unified tokens.css + site.css + hero3d.css.
Zero inline style="", zero Unicode arrows, zero duplicate subpage H1/H2.
"""
import hashlib
from pathlib import Path

OUT_DIR = Path(r"D:\Workspace\bsr\lrdt-3d-and-web\bsr_web_LRDT")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def asset_url(rel_path: str) -> str:
    p = OUT_DIR / rel_path
    if p.exists():
        h = hashlib.md5(p.read_bytes()).hexdigest()[:8]
        return f"{rel_path}?v={h}"
    return rel_path


def t(zh: str, en: str, html: bool = False) -> str:
    zh_e = zh.replace('"', "&quot;")
    en_e = en.replace('"', "&quot;")
    extra = ' data-html="1"' if html else ""
    return f'data-zh="{zh_e}" data-en="{en_e}"{extra}>{zh}'


ARROW_L = '<svg class="link-arrow is-back" viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3M7 4L3 8l4 4"/></svg>'
ARROW_UP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
ARROW_R = '<svg class="link-arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ARROW_EXT = '<svg class="link-arrow is-ext" viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11L11 5M6 5h5v5"/></svg>'
ARROW_POP = '<svg class="mega-link-arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ICO_COPY = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>'
ICO_CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 13l4 4L19 7"/></svg>'
ICO_CHEV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'

POP_ICONS = {
    "cube": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3zM12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "play": '<polygon points="6 4 20 12 6 20 6 4"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/><path d="M3 18l9 5 9-5"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6l7-3z"/>',
    "chart": '<path d="M4 20h16"/><path d="M7 16v-5"/><path d="M12 16V7"/><path d="M17 16v-8"/>',
    "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "lab": '<path d="M9 3h6"/><path d="M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/>',
    "cpu": '<rect x="5" y="5" width="14" height="14" rx="2"/><path d="M9 1v4M15 1v4M9 19v4M15 19v4M1 9h4M1 15h4M19 9h4M19 15h4"/>',
    "hand": '<path d="M8 13V5a1.5 1.5 0 0 1 3 0v5"/><path d="M11 10V4a1.5 1.5 0 0 1 3 0v6"/><path d="M14 10V6a1.5 1.5 0 0 1 3 0v7a6 6 0 0 1-6 6h-1a6 6 0 0 1-5-3l-2-3.5a1.5 1.5 0 0 1 2.4-1.7L8 13"/>',
    "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 14.5L7 21l5-2.5L17 21l-1.5-6.5"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
}


def pop_link(href: str, zh: str, en: str, extra_attrs: str = "") -> str:
    attrs = f" {extra_attrs}" if extra_attrs else ""
    return f'<a class="mega-link" href="{href}"{attrs} {t(zh, en)}</a>'


def render_header(active_nav: str) -> str:
    lrdt_pages = {"home", "lrdt", "testbed", "pipeline", "evaluation", "services", "about"}
    def is_cur(key: str) -> bool:
        return (key == "lrdt" and active_nav in lrdt_pages) or (active_nav == key)
    def cur(key: str) -> str:
        return " current" if is_cur(key) else ""
    def aria_cur(key: str) -> str:
        return ' aria-current="page"' if is_cur(key) else ""

    return f"""
<header class="site-header" id="siteHeader">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="BSR 佰赛睿首页">
      <img src="assets/logo.svg" alt="BSR 佰赛睿">
    </a>

    <nav class="nav-primary" aria-label="主导航">
      <div class="nav-item" data-mega="lrdt">
        <a class="nav-trigger{cur('lrdt')}"{aria_cur('lrdt')} href="index.html">LRDT</a>
      </div>
      <div class="nav-item" data-mega="nmds">
        <a class="nav-trigger{cur('nmds')}"{aria_cur('nmds')} href="nmds.html">NMDS</a>
      </div>
      <div class="nav-item" data-mega="kineforce">
        <a class="nav-trigger" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener"><span>BSR-KineForce</span>{ARROW_EXT}</a>
      </div>
    </nav>

    <div class="header-actions">
      <div class="lang-pill" role="group" aria-label="语言切换">
        <button type="button" class="active" data-lang="zh">中</button>
        <button type="button" data-lang="en">EN</button>
      </div>
      <a class="btn btn-dark btn-sm header-cta" href="#contact" {t('联系我们', 'Contact')}</a>
      <button type="button" class="mobile-toggle" id="mobileToggle" aria-label="展开导航菜单" aria-expanded="false">
        <span></span><span></span>
      </button>
    </div>
  </div>
</header>

<div class="mega-panel" id="megaPanel" role="region" aria-label="导航展开菜单">
  <div class="mega-body" data-mega="lrdt">
    <div class="mega-layout">
      <div class="mega-intro">
        <strong>LRDT</strong>
        <p {t('Locomotion Robot Data &amp; Testing Platform<br>面向运动能力的物理 AI 真值数据与评测基础设施', 'Locomotion Robot Data &amp; Testing Platform<br>Physical AI ground-truth data &amp; evaluation infrastructure for embodied locomotion', html=True)}</p>
        <a class="text-link" href="index.html#lrdt-pillars"><span {t('了解 LRDT', 'Explore LRDT')}</span>{ARROW_R}</a>
      </div>
      <div class="mega-cols">
        <div>
          <div class="mega-col-title" {t('实验底座', 'Testbed')}</div>
          {pop_link("index.html#lab", "3D 实验室导览", "3D lab tour")}
          {pop_link("testbed.html", "丰富的可调参实验场景", "Reconfigurable test scenarios")}
        </div>
        <div>
          <div class="mega-col-title" {t('数据管线', 'Data pipeline')}</div>
          {pop_link("pipeline.html", "七阶段流程与质量门控", "7-stage workflow &amp; quality")}
          {pop_link("pipeline.html#live-replay-sec", "同步数据回放", "Live sync replay")}
        </div>
        <div>
          <div class="mega-col-title" {t('评价体系', 'Evaluation')}</div>
          {pop_link("evaluation.html#evaluation", "三段式评价架构", "3-stage architecture")}
          {pop_link("evaluation.html#flywheel", "迭代支撑与数据飞轮", "Iteration flywheel")}
        </div>
      </div>
    </div>
  </div>

  <div class="mega-body" data-mega="nmds">
    <div class="mega-intro is-wide">
      <strong>NMDS</strong>
      <p {t('Norma Manipulation Data Station · 具身操作数据工位<br>面向操作能力的物理 AI 真值数据与评测基础设施', 'Norma Manipulation Data Station<br>Physical AI ground-truth data &amp; evaluation infrastructure for embodied manipulation', html=True)}</p>
      <a class="text-link" href="nmds.html"><span {t('了解 NMDS', 'Explore NMDS')}</span>{ARROW_R}</a>
    </div>
  </div>

  <div class="mega-body" data-mega="kineforce">
    <div class="mega-feature">
      <div>
        <div class="mega-feature-top">
          <span class="mega-feature-code">BSR-KineForce</span>
          <span class="mega-status-pill is-live">1,000 Hz</span>
        </div>
        <h4 {t('物理真值多模态运动数据集', 'Physics-grounded multimodal locomotion dataset')}</h4>
        <p {t('动捕与测力硬件锁帧，四模态全链路精准同步。', 'Hardware-locked mocap &amp; 6D ground forces, with four-modal full-chain synchronization.', html=True)}</p>
      </div>
      <div class="mega-feature-actions">
        <a class="text-link" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener"><span {t('访问 BSR-KineForce', 'Open BSR-KineForce')}</span>{ARROW_EXT}</a>
        <a class="text-link" href="pipeline.html#repo-tree"><span {t('标准数据结构', 'Repository structure')}</span>{ARROW_R}</a>
      </div>
    </div>
  </div>
</div>
<div class="nav-scrim" aria-hidden="true"></div>

<div class="mobile-drawer" id="mobileDrawer" aria-label="移动端导航">
  <div class="mob-group expanded">
    <button type="button" class="mob-group-btn"><span>LRDT</span>{ICO_CHEV}</button>
    <div class="mob-links">
      <a href="index.html"{" aria-current=\"page\"" if active_nav == "home" else ""} {t('LRDT 平台首页', 'LRDT Home')}</a>
      <a href="index.html#lab" {t('3D 实验室导览', '3D lab tour')}</a>
      <a href="testbed.html"{" aria-current=\"page\"" if active_nav == "testbed" else ""} {t('场景化实验底座', 'Physical testbed')}</a>
      <a href="pipeline.html"{" aria-current=\"page\"" if active_nav == "pipeline" else ""} {t('高质量数据管线', 'Data pipeline')}</a>
      <a href="evaluation.html"{" aria-current=\"page\"" if active_nav == "evaluation" else ""} {t('系统性评价体系', 'Evaluation system')}</a>
    </div>
  </div>
  <div class="mob-group{" expanded" if active_nav == "nmds" else ""}">
    <button type="button" class="mob-group-btn"><span>NMDS</span>{ICO_CHEV}</button>
    <div class="mob-links">
      <a href="nmds.html"{" aria-current=\"page\"" if active_nav == "nmds" else ""} {t('具身操作数据工位', 'Manipulation Data Station')}</a>
    </div>
  </div>
  <div class="mob-group">
    <a class="mob-direct-link" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener">
      <span>BSR-KineForce</span>{ARROW_EXT}
    </a>
  </div>
  <div class="mob-drawer-foot">
    <a class="btn btn-dark" href="#contact" {t('联系我们', 'Contact us')}</a>
  </div>
</div>
"""


def render_inline_contact() -> str:
    return f"""
<section class="contact-section" id="contact">
  <div class="wrap contact-grid">
    <div class="reveal">
      <h2 {t('开启合作交流', 'Work with us')}</h2>

      <div class="contact-info-list">
        <div class="contact-line">
          <div>
            <span class="contact-line-label" {t('联系电话', 'Phone')}</span>
            <strong class="contact-line-val">+86 17384407292</strong>
          </div>
          <button type="button" class="contact-copy-btn" data-copy="+86 17384407292" aria-label="复制电话" title="复制电话">{ICO_COPY}</button>
        </div>
        <div class="contact-line">
          <div>
            <span class="contact-line-label" {t('合作邮箱', 'Email')}</span>
            <strong class="contact-line-val">contact@bsr-robotics.com</strong>
          </div>
          <button type="button" class="contact-copy-btn" data-copy="contact@bsr-robotics.com" aria-label="复制邮箱" title="复制邮箱">{ICO_COPY}</button>
        </div>
        <div class="contact-line">
          <div>
            <span class="contact-line-label" {t('实验室地址', 'Lab address')}</span>
            <strong class="contact-line-val is-addr" {t('南京市建邺区贤坤路江岛智立方 E 座 1 楼', 'Bldg E 1F, Jiangdao Zhili Fang, Jianye, Nanjing')}</strong>
          </div>
        </div>
      </div>

      <ul class="contact-promises">
        <li>{ICO_CHECK}<span {t('1 个工作日内响应', 'Reply within 1 business day')}</span></li>
        <li>{ICO_CHECK}<span {t('支持预约现场参观', 'On-site lab visits available')}</span></li>
        <li>{ICO_CHECK}<span {t('可签署保密协议（NDA）', 'NDA available prior to data review')}</span></li>
      </ul>
    </div>

    <div class="form-wrap reveal reveal-d1">
      <form class="inline-form" id="inquiryForm" novalidate>
        <div class="field">
          <label for="fName"><span {t('姓名 / 职位', 'Name / Role')}</span> <em>*</em></label>
          <input id="fName" name="name" type="text" required placeholder="例如：张工 — 运控算法负责人" data-ph-zh="例如：张工 — 运控算法负责人" data-ph-en="Alex Zhang — Locomotion Lead">
          <span class="field-error" aria-live="polite"></span>
        </div>
        <div class="field">
          <label for="fEmail"><span {t('工作邮箱', 'Work email')}</span> <em>*</em></label>
          <input id="fEmail" name="email" type="email" required placeholder="name@company.com" data-ph-zh="name@company.com" data-ph-en="name@company.com">
          <span class="field-error" aria-live="polite"></span>
        </div>
        <div class="field">
          <label for="fOrg"><span {t('机构 / 企业名称', 'Organization')}</span> <em>*</em></label>
          <input id="fOrg" name="org" type="text" required placeholder="单位全称" data-ph-zh="单位全称" data-ph-en="Company or institute name">
          <span class="field-error" aria-live="polite"></span>
        </div>
        <div class="field">
          <label for="fPhone"><span {t('电话 / 微信（选填）', 'Phone / WeChat (optional)')}</span></label>
          <input id="fPhone" name="phone" type="text" placeholder="便于快速沟通" data-ph-zh="便于快速沟通" data-ph-en="Optional follow-up contact">
          <span class="field-error" aria-live="polite"></span>
        </div>
        <div class="field field-full">
          <label for="fScope"><span {t('合作方向', 'Collaboration topic')}</span></label>
          <select id="fScope" name="scope">
            <option value="运动能力物理真值数据" {t('运动能力物理真值数据', 'Locomotion Physical Ground-Truth Data')}</option>
            <option value="运动能力评测服务" {t('运动能力评测服务', 'Locomotion Evaluation Services')}</option>
            <option value="实验室完整解决方案" {t('实验室完整解决方案', 'Complete Laboratory Solutions')}</option>
            <option value="场景化实验设备" {t('场景化实验设备', 'Scenario-Based Testbed Equipment')}</option>
            <option value="其他技术合作与交流" {t('其他技术合作与交流', 'Other Technical Collaboration & Exchange')}</option>
          </select>
        </div>
        <div class="field field-full">
          <label for="fNotes"><span {t('需求描述（选填）', 'Inquiry details (optional)')}</span></label>
          <textarea id="fNotes" name="notes" placeholder="简述拟与BSR团队交流、合作的方向" data-ph-zh="简述拟与BSR团队交流、合作的方向" data-ph-en="Briefly describe the direction you would like to discuss or collaborate on with the BSR team"></textarea>
        </div>
        <div class="form-err-banner" id="formErrBanner" role="alert"></div>
        <div class="form-foot">
          <span class="form-note" {t('提交后将发送至 contact@bsr-robotics.com', 'Delivered directly to contact@bsr-robotics.com')}</span>
          <button type="submit" class="btn btn-dark btn-submit" id="submitInquiryBtn" {t('发送留言', 'Send message')}</button>
        </div>
      </form>

      <div class="form-success" id="formSuccess" role="status" aria-live="polite">
        <div class="form-success-ico">{ICO_CHECK}</div>
        <h3 {t('已收到您的留言', 'Message received')}</h3>
        <p {t('我们将在 1 个工作日内通过邮件或电话与您联系。', 'Our engineering team will reply within 1 business day.')}</p>
      </div>
    </div>
  </div>
</section>
"""


def render_footer() -> str:
    return f"""
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid footer-grid-minimal">
      <div class="footer-brand">
        <a class="footer-logo-link" href="index.html" aria-label="BSR 佰赛睿首页">
          <img src="assets/logo.svg" alt="BSR 佰赛睿">
        </a>
        <p class="footer-mission" {t('南京佰赛睿智能科技有限公司（简称“BSR智能”）由国际仿生科学院院士领衔创办，汇聚机械力学、生物仿生学、机器人及人工智能等领域的国内外高层次专业人才。公司依托二十余年在动物运动神经调控、运动力学、反力检测与传感信息处理等方面的技术积累和工程实践，构建了面向运动与操作能力的物理AI真值数据与评测基础设施，服务于具身智能领域技术与产品的研发、评价。', 'Founded by an Academician of the International Academy of Bionics, Nanjing BSR Intelligence Technology Co., Ltd. (BSR Intelligence) brings together top talent in mechanics, bionics, robotics, and AI. Backed by over 20 years of engineering in animal motor neural control, biomechanics, reaction-force sensing, and signal processing, BSR builds Physical AI ground-truth data and evaluation infrastructure for embodied locomotion and manipulation.')}</p>
        <nav class="footer-quick-nav" aria-label="页脚快捷导航">
          <a href="index.html" {t('LRDT 首页', 'LRDT Home')}</a>
          <a href="testbed.html" {t('实验底座', 'Testbed')}</a>
          <a href="pipeline.html" {t('数据管线', 'Pipeline')}</a>
          <a href="evaluation.html" {t('评价体系', 'Evaluation')}</a>
          <a href="nmds.html">NMDS</a>
          <a href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener"><span>BSR-KineForce</span>{ARROW_EXT}</a>
        </nav>
      </div>

      <div class="footer-contact-mini">
        <div class="footer-meta-item">
          <span class="footer-meta-label" {t('联系电话', 'Phone')}</span>
          <a href="tel:+8617384407292">+86 17384407292</a>
        </div>
        <div class="footer-meta-item">
          <span class="footer-meta-label" {t('合作邮箱', 'Email')}</span>
          <a href="mailto:contact@bsr-robotics.com">contact@bsr-robotics.com</a>
        </div>
        <div class="footer-meta-item">
          <span class="footer-meta-label" {t('实验室地址', 'Location')}</span>
          <span class="footer-meta-value" {t('南京市建邺区贤坤路江岛智立方 E 座 1 楼', '1F, Building E, Jiangdao Zhilifang, Xiankun Rd, Jianye District, Nanjing')}</span>
        </div>
      </div>
    </div>

    <div class="footer-bottom">
      <span {t('© 2026 南京佰赛睿智能科技有限公司', '© 2026 Nanjing BSR Intelligence Technology Co., Ltd.')}</span>
      <a class="footer-icp" href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">苏ICP备2026107241号-1</a>
    </div>
  </div>
</footer>
<button type="button" class="back-to-top" id="backToTop" aria-label="返回顶部" title="返回顶部" data-aria-zh="返回顶部" data-aria-en="Back to top">
  <svg class="btt-ring" viewBox="0 0 44 44" aria-hidden="true">
    <circle class="btt-track" cx="22" cy="22" r="20"/>
    <circle class="btt-progress" id="bttProgress" cx="22" cy="22" r="20"/>
  </svg>
  <span class="btt-arrow" aria-hidden="true">{ARROW_UP}</span>
</button>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
"""


def render_page(filename: str, active_nav: str, title_zh: str, title_en: str, main_html: str, use_fullbleed_hero: bool = False) -> None:
    hero_css = f'\n  <link rel="stylesheet" href="{asset_url("assets/hero3d.css")}">' if use_fullbleed_hero else ""
    hero_js = f'\n  <script src="{asset_url("assets/hero3d.js")}"></script>' if use_fullbleed_hero else ""
    body_cls = ' class="overview"' if use_fullbleed_hero else ""
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_zh}</title>
  <link rel="icon" type="image/png" href="assets/bsr-favicon.png">
  <link rel="apple-touch-icon" href="assets/bsr-favicon.png">
  <link rel="preload" href="assets/fonts/noto-sans-sc-subset.woff2" as="font" type="font/woff2" crossorigin>{f'\n  <link rel="preload" href="{asset_url("assets/room.webp")}" as="image" type="image/webp">\n  <link rel="preload" href="{asset_url("assets/lab_model.glb")}" as="fetch" crossorigin="anonymous">' if use_fullbleed_hero else ''}
  <link rel="stylesheet" href="{asset_url("assets/tokens.css")}">
  <link rel="stylesheet" href="{asset_url("assets/site.css")}">{hero_css}
</head>
<body{body_cls} data-title-zh="{title_zh}" data-title-en="{title_en}">
  {render_header(active_nav)}
  <main>
    {main_html}
  </main>
  {render_footer()}
  <script src="{asset_url("assets/site.js")}"></script>{hero_js}
</body>
</html>
"""
    (OUT_DIR / filename).write_text(html, encoding="utf-8")
    print(f"Generated {filename} ({len(html):,} chars)")


def fullbleed_hero_html() -> str:
    return f"""
  <div id="heroSplash" role="status" aria-live="polite" aria-label="3D 物理实验空间加载中">
    <div class="splash-core">
      <img class="splash-logo" src="assets/logo.svg" alt="BSR 佰赛睿">
      <div class="splash-line" aria-hidden="true"><span></span></div>
      <p class="splash-note" {t('正在进入物理实验空间', 'Entering physical testbed')}</p>
    </div>
  </div>

  <section id="lab" aria-label="物理 AI 真值数据与性能评测三维实验空间">
    <div id="stage"></div>
    <div id="poster" aria-hidden="true">
      <img id="room" src="{asset_url('assets/room.webp')}" data-overview-src="{asset_url('assets/room.webp')}" alt="">
    </div>
    <div id="shade" aria-hidden="true"></div>
    <div id="stageLoading" role="status" aria-live="polite"><span {t('3D 交互场景加载中…', 'Loading interactive 3D…')}</span></div>

    <section id="intro">
      <div class="hero-product"><strong>LRDT</strong><span>Locomotion Robot Data &amp; Testing Platform</span></div>
      <h1 {t('<span class="t-mute">面向运动能力的</span>物理 AI<br>真值数据<span class="t-mute">与</span>评测<span class="t-mute">基础设施</span>', '<span class="t-mute">Physical AI</span><br>Ground Truth<span class="t-mute"> &amp;</span><br>Evaluation Infrastructure', html=True)}</h1>
      <p class="sub" {t('一个场景化实验底座、一条高质量数据管线、一套系统性评价体系，打通物理世界到策略进化的闭环。', 'One physical testbed, one data pipeline and one evaluation system — closing the loop from physical experiments to policy evolution.')}</p>
      <div class="actions">
        <button class="primary" id="tour" type="button">
          <i data-icon="play"></i>
          <span {t('沉浸式导览', 'Guided tour')}</span>
        </button>
        <a class="action-pill" href="pipeline.html#live-replay-sec">
          <span {t('探索数据回放', 'Live replay')}</span>
          {ARROW_R}
        </a>
      </div>
    </section>

    <div id="pauseGuide" role="status" aria-live="polite">
      <span class="tour-live-dot" aria-hidden="true"></span>
      <span class="tour-label" {t('导览中', 'Touring')}</span>
      <span class="tour-sep" aria-hidden="true">·</span>
      <strong id="tourSceneName" {t('平面场地', 'Level ground')}</strong>
      <span id="tourStepCount">01/09</span>
      <button id="stopTourBtn" type="button" aria-label="结束导览">
        <i data-icon="pause"></i>
        <span {t('结束导览', 'End tour')}</span>
      </button>
      <span class="tour-progress-track" aria-hidden="true"><b id="tourProgressBar"></b></span>
    </div>

    <div id="anchors" role="group" aria-label="三维测试场地热点"></div>

    <aside id="details" aria-live="polite">
      <div class="detail-grab" aria-hidden="true"></div>
      <div class="detail-top">
        <button class="back" data-to="1" type="button">
          <i data-icon="back"></i>
          <span {t('返回全览', 'All zones')}</span>
        </button>
        <div class="detail-nav">
          <span class="detail-index" id="detailIndex">01 / 09</span>
          <button id="prevScene" type="button" title="上一场地 (←)" aria-label="上一场地"><i data-icon="chevL"></i></button>
          <button id="nextScene" type="button" title="下一场地 (→)" aria-label="下一场地"><i data-icon="chevR"></i></button>
        </div>
      </div>
      <div class="detail-content" id="detailContent">
        <h2 id="detailTitle" {t('平面场地', 'Level ground')}</h2>
        <div class="detail-media" id="detailMedia">
          <img id="detailImg" src="{asset_url('assets/zones/level.webp')}" alt="平面场地实景图" decoding="async">
        </div>
        <p id="detailDesc"></p>
        <div class="detail-specs" id="tech"></div>
        <div class="detail-footer">
          <a class="action" id="detailCta" href="pipeline.html#live-replay-sec">
            <span id="detailCtaText" {t('查看动捕与测力回放', 'Explore live replay')}</span>
            {ARROW_R}
          </a>
        </div>
      </div>
    </aside>

    <div class="stage-controls">
      <div id="guide" aria-hidden="true">
        <svg viewBox="0 0 32 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
          <path d="M8 7C3 8 1 10 1 12s5 5 15 5 15-3 15-5-3-4-7-5M13 13l4 4-4 4M16 3v7"/>
        </svg>
        <span {t('拖动环视', 'Drag to orbit')}</span>
        <em>·</em>
        <span {t('点击进入场地', 'Click zone')}</span>
      </div>
      <div class="utility" role="toolbar" aria-label="三维视角控制">
        <button id="pins" aria-pressed="true" title="隐藏场景热点" aria-label="隐藏场景热点"><i data-icon="pin"></i></button>
        <button id="minus" title="拉远视角" aria-label="拉远视角"><i data-icon="minus"></i></button>
        <button id="plus" title="拉近视角" aria-label="拉近视角"><i data-icon="plus"></i></button>
        <button id="reset" title="重置视角" aria-label="重置视角"><i data-icon="reset"></i></button>
        <button id="full" title="全屏浏览" aria-label="全屏浏览"><i data-icon="full"></i></button>
      </div>
    </div>

    <div id="directory">
      <div id="dockInner">
        <div id="strip" role="group" aria-label="测试场地导航">
          <span id="dockPill" aria-hidden="true"></span>
          <button class="dock-home active" data-to="1" aria-current="location" title="实验室全览">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/></svg>
            <span {t('全览', 'Overview')}</span>
          </button>
          <span class="dock-divider" aria-hidden="true"></span>
        </div>
      </div>
    </div>

    <span id="fallback" role="status" hidden {t('静态全览模式', 'Static preview mode')}</span>
  </section>
    """


def replay_widget_html(lazy: bool = True) -> str:
    rep_url = asset_url("replay.html")
    src_attr = f'data-src="{rep_url}"' if lazy else f'src="{rep_url}"'
    return f"""
    <div class="replay-wrap" id="live-replay">
      <div class="replay-bar">
        <div class="replay-bar-title">
          <span class="live-dot" aria-hidden="true"></span>
          <span {t('同步数据回放', 'Live sync replay')}</span>
        </div>
        <a class="text-link" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener">
          <span>BSR-KineForce</span>{ARROW_EXT}
        </a>
      </div>
      <iframe id="motion" class="replay-iframe" {src_attr} title="KINEFORCE 动捕骨架、SMPL 网格点与六维力同步回放"></iframe>
    </div>
    """


def section_head(h_zh: str, h_en: str, p_zh: str = "", p_en: str = "", link: str = "", center: bool = False, h_html: bool = False) -> str:
    cls = "section-head reveal" + (" is-center" if center else "")
    p_html = f'<p {t(p_zh, p_en)}</p>' if p_zh else ""
    h_html_str = f'<h2 {t(h_zh, h_en, html=h_html)}</h2>'
    if center:
        return f'<div class="{cls}">{h_html_str}{p_html}{link}</div>'
    return f'<div class="{cls}">{h_html_str}<div class="head-aside">{p_html}{link}</div></div>'


def home_lrdt_pillars_html() -> str:
    tiles = [
        ("01", "一个场景化实验底座", "One physical testbed",
         "", "",
         [
             ("一族自研计量级实验设备", "In-house metrology-grade test equipment"),
             ("工况参数连续可调", "Continuously adjustable test parameters"),
             ("全地形地面测力与动捕", "Full-terrain 6D force &amp; optical mocap"),
             ("服务于数采与评测", "Serving both data capture &amp; evaluation"),
         ],
         "testbed.html", "查看实验底座", "Explore the testbed",
         asset_url("assets/shot_2.webp"), "可调物理地形实验场地"),
        ("02", "一条高质量数据管线", "One data pipeline",
         "", "",
         [
             ("全链路质量门控", "End-to-end quality gating"),
             ("多维度标签标注", "Multi-dimensional annotation"),
             ("自动化数据处理", "Automated data processing"),
             ("通用骨骼与格式转换", "Unified skeleton &amp; format conversion"),
         ],
         "pipeline.html", "查看数据管线", "Explore the pipeline",
         asset_url("assets/shot_0.webp"), "测力阵列与光学动捕采集现场"),
        ("03", "一套系统性评价体系", "One evaluation system",
         "", "",
         [
             ("运动能力与评分维度矩阵", "Locomotion capability &amp; scoring matrix"),
             ("对齐行业规范", "Aligned with industry standards"),
             ("响应企业定制", "Customizable for enterprise needs"),
             ("迭代支撑与数据飞轮", "Iteration support &amp; data flywheel"),
         ],
         "evaluation.html", "查看评价体系", "Explore evaluation",
         asset_url("assets/zones/lift.webp"), "升降台攀越评测场景"),
    ]
    def render_body(dz, de, pts):
        if pts:
            lis = "".join(f'<li><span {t(pz, pe, html=True)}</span></li>' for pz, pe in pts)
            return f'<ul class="pillar-points">{lis}</ul>'
        return f'<p {t(dz, de)}</p>'

    cards = "\n".join(f"""
          <article class="pillar-tile">
            <div class="pillar-copy">
              <span class="pillar-num">{num}</span>
              <h3 {t(hz, he)}</h3>
              {render_body(dz, de, pts)}
              <a class="text-link pillar-hit" href="{href}"><span {t(lz, le)}</span>{ARROW_R}</a>
            </div>
            <div class="pillar-media"><img src="{img}" alt="{alt}" decoding="async"></div>
          </article>""" for num, hz, he, dz, de, pts, href, lz, le, img, alt in tiles)
    head = section_head(
        '一个底座<span class="hd-dot">·</span>一条管线<span class="hd-dot">·</span>一套体系',
        'One Testbed<span class="hd-dot">·</span>One Pipeline<span class="hd-dot">·</span>One System',
        '服务于具身机器人运动能力的物理 AI 真值数采与性能评测',
        'Serving Physical AI ground-truth data capture &amp; performance evaluation for embodied locomotion',
        center=True, h_html=True)
    return f"""
    <section class="section" id="lrdt-pillars">
      <div class="wrap">
        {head}
        <div class="pillar-grid reveal reveal-d1">{cards}
        </div>
      </div>
    </section>
    """


# ==========================================================================
# HOMEPAGE SECTIONS (Zero-Click Scannable Showcase)
# ==========================================================================
def home_pipeline_html() -> str:
    highlights = [
        ("07 STAGES", "七阶段闭环处理", "7-stage workflow",
         "采集、清洗到发布，全程可追溯。",
         "Traceable from capture to verified release."),
        ("G1 – G10", "十项物理质量门控", "10 quality checks",
         "门控同步、力学与自然度，不达标即拦截。",
         "Checks sync, force realism &amp; natural motion."),
        ("L0 – L5 · 4 FORMATS", "六层标注与多格式交付", "6-layer labels &amp; 4 formats",
         "同步输出运动、力学、骨骼与脱敏视频。",
         "Synced motion, forces, skeletons &amp; blurred video."),
    ]
    hl_html = "\n".join(
        f"""<a class="home-pipe-card" href="pipeline.html">
            <span class="mod-tag">{code}</span>
            <h3 {t(tz, te, html=True)}</h3>
            <p {t(dz, de, html=True)}</p>
          </a>"""
        for code, tz, te, dz, de in highlights
    )
    head = section_head(
        '一条高质量数据管线', 'A high-quality data pipeline',
        '从采集、清洗到质检，交付可直接训练的高质量多模态数据。',
        'From capture and cleaning to QA — delivering ready-to-train multimodal data.',
        f'<a class="text-link" href="pipeline.html"><span {t("查看完整管线", "Full pipeline")}</span>{ARROW_R}</a>')
    return f"""
    <section class="section section-subtle" id="pipeline">
      <div class="wrap">
        {head}
        <div class="reveal reveal-d1">
          {replay_widget_html(lazy=True)}
        </div>
        <div class="home-pipe-highlights reveal reveal-d2">
          {hl_html}
        </div>
      </div>
    </section>
    """


def home_evaluation_html(is_subpage: bool = False) -> str:
    inputs = [
        ("标准规范", "Standards", "国家标准、团标与国际规范", "National &amp; ISO standards"),
        ("公开基准", "Public benchmarks", "行业榜单与评测协议", "Leaderboard protocols"),
        ("企业定制", "Enterprise custom", "专属评测指标与基线对比", "Custom metrics &amp; baselines"),
        ("任务反推", "Task-driven", "从实际作业场景反推测试要求", "From real tasks to test specs"),
        ("人类基线", "Human baseline", "以人类运动表现作为参考区间", "Human performance reference"),
    ]
    matrix_rows = [
        ("D1", "基础移动", "Basic Locomotion", [1, 1, 1, 0, 1]),
        ("D2", "地形适应", "Terrain Adaptation", [1, 1, 1, 0, 1]),
        ("D3", "抗扰与平衡", "Disturbance &amp; Balance", [1, 1, 0, 0, 1]),
        ("D4", "负载移动", "Loaded Locomotion", [1, 1, 1, 0, 1]),
        ("D5", "持久与可靠", "Endurance &amp; Reliability", [1, 1, 1, 0, 1]),
        ("D6", "恢复与安全", "Recovery &amp; Safety", [1, 1, 0, 1, 1]),
    ]
    outputs = [
        ("能力报告", "Capability report", "全面评级，支持追溯原始证据", "Full ratings backed by raw evidence"),
        ("能力画像", "Capability profile", "直观呈现当前版本优劣势", "Clear strengths &amp; gaps overview"),
        ("回归对比", "Regression diff", "同条件下量化不同版本提升", "Apples-to-apples release gains"),
        ("榜单口径", "Leaderboard score", "直接对接公开基准计分", "Public benchmark scoring"),
    ]

    inputs_html = "\n".join(
        f"""<li class="eval-io-item">
              <strong {t(tz, te)}</strong>
              <span {t(dz, de, html=True)}</span>
            </li>"""
        for tz, te, dz, de in inputs
    )
    outputs_html = "\n".join(
        f"""<li class="eval-io-item">
              <strong {t(tz, te)}</strong>
              <span {t(dz, de, html=True)}</span>
            </li>"""
        for tz, te, dz, de in outputs
    )
    m_rows_html = []
    for code, dz, de, marks in matrix_rows:
        cells = "".join(
            f'<td><span class="eval-dot {"is-primary" if m else "is-mode"}" aria-label="{"主评" if m else "依测试模式"}"></span></td>'
            for m in marks
        )
        m_rows_html.append(
            f'<tr><th><span class="eval-dom-code">{code}</span><span {t(dz, de, html=True)}</span></th>{cells}</tr>'
        )

    sec_head = (
        section_head(
            '三段式评价架构', 'Three-stage evaluation architecture',
            '接入多源评测需求，经由统一评分体系，按需输出各类专业报告。',
            'Flexible inputs into one unified scoring framework, delivering tailored reports.',
            f'<a class="text-link" href="#flywheel"><span {t("查看数据飞轮", "Iteration flywheel")}</span>{ARROW_R}</a>'
        )
        if is_subpage
        else section_head(
            '一套系统性评价体系', 'A systematic evaluation system',
            '可测量 · 可归因 · 可回归',
            'Measurable · Attributable · Repeatable',
            f'<a class="text-link" href="evaluation.html"><span {t("完整评价体系", "Full evaluation")}</span>{ARROW_R}</a>'
        )
    )

    return f"""
    <section class="section section-dark" id="evaluation">
      <div class="wrap">
        {sec_head}

        <div class="eval-arch reveal reveal-d1">
          <div class="eval-col eval-col-side">
            <div class="eval-col-head">
              <span class="eval-step">01</span>
              <h3 {t('多源输入', 'Multi-source inputs')}</h3>
            </div>
            <ul class="eval-io-list">
              {inputs_html}
            </ul>
          </div>

          <div class="eval-col eval-col-core">
            <div class="eval-col-head">
              <span class="eval-step">02</span>
              <h3 {t('统一骨架', 'Unified skeleton')}</h3>
              <div class="eval-legend">
                <span><i class="eval-dot is-primary"></i><em {t('主评', 'Primary')}</em></span>
                <span><i class="eval-dot is-mode"></i><em {t('依模式', 'Mode-based')}</em></span>
              </div>
            </div>

            <div class="eval-matrix-wrap">
              <table class="eval-matrix" aria-label="六大运动能力域 × 五维评分矩阵">
                <thead>
                  <tr>
                    <th {t('六大能力域 × 五维评分', '6 Domains × 5 Dimensions')}</th>
                    <th><b>M1</b><span {t('完成性', 'Completion')}</span></th>
                    <th><b>M2</b><span {t('稳定性', 'Stability')}</span></th>
                    <th><b>M3</b><span {t('效率', 'Efficiency')}</span></th>
                    <th><b>M4</b><span {t('自主性', 'Autonomy')}</span></th>
                    <th><b>M5</b><span {t('一致性', 'Consistency')}</span></th>
                  </tr>
                </thead>
                <tbody>
                  {''.join(m_rows_html)}
                </tbody>
              </table>
            </div>

            <div class="eval-core-pair">
              <div class="eval-core-box">
                <strong {t('指标字典', 'Metric dictionary')}</strong>
                <span {t('统一定义 · 来源清晰 · 版本可溯', 'Clear definitions · Traceable · Versioned')}</span>
              </div>
              <div class="eval-core-box">
                <strong {t('算法引擎', 'Algorithm engine')}</strong>
                <span {t('自动识别 · 客观评分 · 生成报告', 'Auto detection · Scoring · Reporting')}</span>
              </div>
            </div>
          </div>

          <div class="eval-col eval-col-side">
            <div class="eval-col-head">
              <span class="eval-step">03</span>
              <h3 {t('多样化输出', 'Diverse outputs')}</h3>
            </div>
            <ul class="eval-io-list">
              {outputs_html}
            </ul>
          </div>
        </div>

        <div class="eval-principle reveal reveal-d2">
          <span {t('架构稳定 · 指标可扩展 · 全程版本可追溯', 'Stable architecture · Extensible metrics · Fully traceable')}</span>
          <em {t('统一标尺，客观对比每一次迭代', 'One objective ruler for every iteration')}</em>
        </div>
      </div>
    </section>
    """


def home_services_html() -> str:
    head = section_head(
        '服务', 'Services',
        '提供可直接用于训练的物理真值数据，也开放场景化实验场地进行第三方评测。',
        'Training-ready ground-truth data, and our physical testbed for third-party evaluation.')
    return f"""
    <section class="section" id="services">
      <div class="wrap">
        {head}
        <div class="services-duo reveal reveal-d1">
          <article class="svc-card" id="data-service">
            <div class="svc-media svc-media-typo">
              <div class="svc-wordmark">BSR-KineForce</div>
              <div class="svc-spec-line"><span>Mocap</span><span>6D GRF</span><span>SMPL</span><span>Video</span><span>1,000 Hz</span></div>
            </div>
            <div class="svc-body">
              <h3 {t('数据服务', 'Data services')}</h3>
              <p {t('BSR-KineForce 汇集动捕与测力硬件锁帧、四模态精准同步的真值数据，支持数据集授权与按工况定制采集。', 'BSR-KineForce brings hardware-locked mocap &amp; 6D ground forces with synchronized multimodal telemetry, via dataset licensing or custom capture.', html=True)}</p>
              <div class="svc-actions">
                <a class="btn btn-dark" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener"><span {t('访问 BSR-KineForce', 'Open BSR-KineForce')}</span>{ARROW_EXT}</a>
                <a class="text-link" href="#contact"><span {t('定制采集', 'Custom capture')}</span>{ARROW_R}</a>
              </div>
            </div>
          </article>

          <article class="svc-card" id="eval-service">
            <div class="svc-media">
              <img src="assets/zones/level.webp" alt="场景化实验场地实测现场" decoding="async">
            </div>
            <div class="svc-body">
              <h3 {t('评测服务', 'Evaluation services')}</h3>
              <p {t('在我们的场景化实验场地进行进场实测，覆盖步态、续航、能耗、耐久、负载与抗干扰，输出可追溯的定量评测报告。', 'On-site testing in our physical testbed across gait, endurance, energy, durability, payload and disturbance, with traceable reports.')}</p>
              <div class="svc-actions">
                <a class="btn btn-dark" href="#contact" {t('预约评测', 'Book a test')}</a>
                <a class="text-link" href="testbed.html"><span {t('浏览实验场地', 'View the testbed')}</span>{ARROW_R}</a>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>
    """


def home_about_html() -> str:
    return f"""
    <section class="section section-subtle" id="about">
      <div class="wrap">
        <div class="about-band">
          <div class="about-media reveal">
            <img src="{asset_url('assets/about.webp')}" alt="佰赛睿物理实验环境" decoding="async">
          </div>
          <div class="about-copy reveal reveal-d1">
            <h2 {t('关于佰赛睿', 'About BSR')}</h2>
            <p {t('南京佰赛睿智能科技有限公司由<strong>国际仿生科学院院士</strong>领衔创办，依托二十余年运动力学与六维反力检测积累，构建软硬件一体化的物理 AI 真值数据与评测基础设施。', 'Founded by an <strong>Academician of the International Academy of Bionics</strong>, BSR builds integrated ground-truth capture and evaluation platforms on 20+ years of biomechanics research.', html=True)}</p>
            <div class="about-rows">
              <div class="about-row"><strong {t('20+ 年', '20+ years')}</strong><span {t('运动力学与六维反力研究', 'Biomechanics &amp; 6D force research', html=True)}</span></div>
              <div class="about-row"><strong {t('全栈自研', 'Full stack')}</strong><span {t('地形、测力、工位与软件一体', 'Terrains, plates, stations &amp; software', html=True)}</span></div>
              <div class="about-row"><strong {t('开放兼容', 'Open formats')}</strong><span>AMASS / SMPL / LeRobot</span></div>
            </div>
            <div class="mt-32">
              <a class="text-link" href="about.html"><span {t('了解佰赛睿', 'More about BSR')}</span>{ARROW_R}</a>
            </div>
          </div>
        </div>
      </div>
    </section>
    """


# ==========================================================================
# SUBPAGE SECTIONS (Zero Duplicate H1/H2, Sticky Sub-Nav, Scrollable Tables)
# ==========================================================================
def render_breadcrumb(cur_zh: str, cur_en: str, is_lrdt: bool = True) -> str:
    if is_lrdt:
        return f"""
        <nav class="page-breadcrumb" aria-label="面包屑导航">
          <a class="crumb-back" href="index.html#lrdt-pillars">{ARROW_L}<span {t('返回 LRDT 总览', 'Back to LRDT')}</span></a>
          <span class="crumb-sep" aria-hidden="true">/</span>
          <a class="crumb-link" href="index.html">LRDT</a>
          <span class="crumb-sep" aria-hidden="true">/</span>
          <span class="crumb-current" {t(cur_zh, cur_en)}</span>
        </nav>"""
    return f"""
        <nav class="page-breadcrumb" aria-label="面包屑导航">
          <a class="crumb-back" href="index.html">{ARROW_L}<span {t('返回官网首页', 'Back to home')}</span></a>
          <span class="crumb-sep" aria-hidden="true">/</span>
          <span class="crumb-current" {t(cur_zh, cur_en)}</span>
        </nav>"""


def render_chapter_nav(prev_href: str, prev_label_zh: str, prev_label_en: str, prev_title_zh: str, prev_title_en: str,
                       next_href: str, next_label_zh: str, next_label_en: str, next_title_zh: str, next_title_en: str) -> str:
    return f"""
    <section class="chapter-nav-band" aria-label="章节导航">
      <div class="wrap chapter-nav-grid">
        <a class="chapter-nav-card is-prev" href="{prev_href}">
          <span class="chapter-nav-kicker">{ARROW_L}<span {t(prev_label_zh, prev_label_en)}</span></span>
          <strong {t(prev_title_zh, prev_title_en)}</strong>
        </a>
        <a class="chapter-nav-card is-next" href="{next_href}">
          <span class="chapter-nav-kicker"><span {t(next_label_zh, next_label_en)}</span>{ARROW_R}</span>
          <strong {t(next_title_zh, next_title_en)}</strong>
        </a>
      </div>
    </section>"""


def sub_nav_bar(items: list[tuple[str, str, str]], back_href: str = "index.html#lrdt-pillars", back_zh: str = "LRDT 总览", back_en: str = "LRDT", pillar_key: str | None = None) -> str:
    links = "\n".join(
        f'<a href="{href}"{" class=\"active\"" if i == 0 else ""} {t(zh, en)}</a>'
        for i, (href, zh, en) in enumerate(items)
    )
    siblings_html = ""
    if pillar_key:
        pillars = [
            ("testbed", "testbed.html", "01 实验底座", "01 Testbed"),
            ("pipeline", "pipeline.html", "02 数据管线", "02 Pipeline"),
            ("evaluation", "evaluation.html", "03 评价体系", "03 Evaluation"),
        ]
        s_links = "".join(
            f'<a href="{phref}" class="sub-sibling{" is-current" if pkey == pillar_key else ""}"{" aria-current=\"page\"" if pkey == pillar_key else ""} {t(pzh, pen)}</a>'
            for pkey, phref, pzh, pen in pillars
        )
        siblings_html = f'<div class="sub-nav-siblings" aria-label="LRDT 三大板块切换">{s_links}</div>'
    return f"""
    <nav class="sub-nav-bar" aria-label="页内导航">
      <div class="wrap sub-nav-inner">
        <a class="sub-nav-home" href="{back_href}">{ARROW_L}<span {t(back_zh, back_en)}</span></a>
        <span class="sub-nav-div" aria-hidden="true"></span>
        <div class="sub-nav-anchors">{links}</div>
        {siblings_html}
      </div>
    </nav>
    """


def subpage_pipeline_html() -> str:
    stages = [
        ("01", "制定规范", "Standards",
         "统一动作分类、场地布局与质检红线。",
         "Unify actions, lab layout &amp; quality rules.",
         "采集规范", "Spec"),
        ("02", "现场采集", "Capture",
         "多设备同步录制，原档只读封存。",
         "Synced multi-sensor recording, read-only raw.",
         "原始档案", "Raw"),
        ("03", "自动清洗", "Cleaning",
         "时间轴精准对齐、校准测力，滤杂点不插值。",
         "Sync clocks, calibrate forces &amp; filter noise.",
         "干净数据", "Clean"),
        ("04", "分层标注", "Labeling",
         "自动标记触地受力、速度指令与分段。",
         "Auto-label contact, commands &amp; action slices.",
         "六层标签", "Labels"),
        ("05", "格式转换", "Export",
         "同步导出骨骼、力学文件与脱敏视频。",
         "Export skeletons, biomechanics &amp; blurred video.",
         "四类格式", "Formats"),
        ("06", "质量检测", "Quality",
         "十项物理指标自动评分，不达标拦截。",
         "Score 10 physical checks and block flaws.",
         "质检报告", "QC"),
        ("07", "校验发布", "Release",
         "防篡改核验后，同步发布多端仓库。",
         "Tamper-proof check &amp; multi-channel release.",
         "成品数据", "Dataset"),
    ]

    p7_cards = "\n".join(
        f"""<article class="p7-step">
              <div class="p7-step-node"><span>{num}</span></div>
              <div class="p7-step-card">
                <h3 {t(tz, te, html=True)}</h3>
                <p {t(dz, de, html=True)}</p>
                <span class="p7-step-out" {t(oz, oe, html=True)}</span>
              </div>
            </article>"""
        for num, tz, te, dz, de, oz, oe in stages
    )

    labels = [
        ("L0", "逐毫秒", "Per-ms", "数据有效标记", "Validity",
         "区分真实零力与设备漏测，不误判。",
         "Separates real zero force from missing readings."),
        ("L1", "每步 / 每帧", "Step / Frame", "落地与受力", "Foot contact",
         "标注左右脚触地、单脚测力与共板范围。",
         "Marks foot contact, single-foot forces &amp; co-plate bounds."),
        ("L2", "动作分段", "Segments", "指令与切分", "Commands",
         "计算速度转向，切分直行与转弯动作。",
         "Computes speed commands and slices single actions."),
        ("L3", "整次实验", "Episode", "场景与负载", "Conditions",
         "记录地形、坡度、负重与外部干扰。",
         "Records terrain, slope, payload &amp; disturbances."),
        ("L4", "自动评级", "Auto-graded", "质量与可用性", "Quality grade",
         "回填质量等级，标明可直接训练片段。",
         "Assigns quality grades and marks train-ready clips."),
        ("L5", "匿名信息", "Anonymized", "体测与隐私", "Body profile",
         "脱敏记录身高体重及肢体比例。",
         "Anonymized height, weight &amp; limb proportions."),
    ]
    l_cards = "\n".join(
        f"""<article class="lcard">
              <div class="lcard-head">
                <span class="lcard-code">{lid}</span>
                <span class="lcard-gran" {t(gz, ge)}</span>
              </div>
              <h3 {t(tz, te, html=True)}</h3>
              <p class="lcard-desc" {t(dz, de, html=True)}</p>
            </article>"""
        for lid, gz, ge, tz, te, dz, de in labels
    )

    formats = [
        ("01 · SMPL / AMASS", "通用人体骨骼", "Human Skeleton",
         "同一人体型一致、合规纯净，直接用于人形机器人动作迁移训练。",
         "Consistent body shape &amp; clean license for robot retargeting.",
         "50 Hz · 适配 GMR / PHC / ASAP", "50 Hz · GMR / PHC / ASAP"),
        ("02 · PARQUET / LEROBOT", "运动与足底力学", "Motion &amp; Foot Forces",
         "打包全身轨迹、每秒 1,000 次足底受力与六层标签，开箱即训。",
         "Full-body motion, 1,000 Hz foot forces &amp; labels ready to train.",
         "100 Hz 动捕 + 1,000 Hz 测力", "100 Hz mocap + 1,000 Hz force"),
        ("03 · C3D", "标准生物力学", "Biomechanics File",
         "国际通用生物力学文件，直接导入主流科研与步态分析工具。",
         "International biomechanics file compatible with gait analysis tools.",
         "主流科研工具直读", "Direct research import"),
        ("04 · MP4", "脱敏参考视频", "Blurred Video",
         "与力学数据精准同步的现场画面，全程自动模糊人物头部。",
         "Time-synced video with automatic head-blur privacy protection.",
         "30 fps · 全程隐私脱敏", "30 fps · Auto head blur"),
    ]
    fmt_cards = "\n".join(
        f"""<article class="fmt-card">
              <span class="fmt-kicker">{kicker}</span>
              <h3 {t(tz, te, html=True)}</h3>
              <p {t(dz, de, html=True)}</p>
              <div class="fmt-spec" {t(sz, se, html=True)}</div>
            </article>"""
        for kicker, tz, te, dz, de, sz, se in formats
    )

    gates = [
        ("G1", "数据完整", "Data integrity",
         "无缺漏乱码，格式统一连贯。",
         "No missing values or broken formats.",
         "100% 必过", "100% pass"),
        ("G2", "时间同步", "Time sync",
         "动捕与测力毫秒级同步对齐。",
         "Millisecond-level sync between mocap and force plates.",
         "S 级 ≤ 5 ms", "S-tier ≤ 5 ms"),
        ("G3", "测力稳定", "Force stability",
         "空载归零校验，监控底噪并拦截过载。",
         "Zero-load calibration, noise monitoring &amp; overload block.",
         "底噪 ≤ 0.5 N", "Noise ≤ 0.5 N"),
        ("G4", "动捕精准", "Motion fidelity",
         "严控丢点跳变与皮肤晃动。",
         "Tight control of dropouts &amp; drift.",
         "丢点 ≤ 0.2%", "Dropout ≤ 0.2%"),
        ("G5", "姿态连贯", "Smooth posture",
         "关节转动自然，无突变抖动。",
         "Smooth joint motion, zero glitches.",
         "零异常翻转", "Zero flips"),
        ("G6", "力学自洽", "Force realism",
         "地面测力与人体运动吻合。",
         "Ground forces match body dynamics.",
         "误差 ≤ 3%", "Error ≤ 3%"),
        ("G7", "足底不滑", "No foot slip",
         "落地站稳，无虚假“溜冰”滑移。",
         "Planted feet stay firm without skating.",
         "滑移 ≤ 15 mm/s", "Slip ≤ 15 mm/s"),
        ("G8", "足底不穿地", "No floor clip",
         "脚底紧贴地面，不陷入地底。",
         "Feet stay cleanly on the ground.",
         "穿地 ≤ 0.5 mm", "Clip ≤ 0.5 mm"),
        ("G9", "骨骼贴合", "Skeleton fit",
         "同一人体型一致，模型贴合。",
         "Consistent shape with tight fit.",
         "误差 ≤ 10 mm", "Error ≤ 10 mm"),
        ("G10", "动作自然", "Natural motion",
         "关节不超限，摆腿流畅自然。",
         "Natural joint limits &amp; smooth swing.",
         "异常 ≤ 0.1%", "Anomalies ≤ 0.1%"),
    ]
    gate_cards = "\n".join(
        f"""<article class="gate-card">
              <div class="gate-card-head">
                <span class="gate-id">{gid}</span>
                <h3 {t(nz, ne, html=True)}</h3>
              </div>
              <p class="gate-desc" {t(dz, de, html=True)}</p>
              <div class="gate-spec-line" {t(sz, se)}</div>
            </article>"""
        for gid, nz, ne, dz, de, sz, se in gates
    )

    repo_tree_html = "\n".join([
        '<span class="rt-dir">BSR-KINEFORCE/</span>',
        f'├── <span class="rt-file">README.md / README-zh.md</span>             <span class="rt-com" {t("# 中英文说明", "# Bilingual docs")}</span>',
        f'├── <span class="rt-file">LICENSE · RELEASE_NOTES.md</span>           <span class="rt-com" {t("# 许可与版本说明", "# License &amp; release notes", html=True)}</span>',
        f'├── <span class="rt-file">RELEASE_MANIFEST.json</span>                <span class="rt-com" {t("# 防篡改校验清单", "# Tamper-proof manifest")}</span>',
        f'├── <span class="rt-dir">meta/</span>                                <span class="rt-com" {t("# 全局索引与质检汇总", "# Global index &amp; QC summary", html=True)}</span>',
        f'└── <span class="rt-dir">C1_locomotion/S01_walk_normal/</span>       <span class="rt-com" {t("# 6 类步态子集", "# 6 locomotion subsets")}</span>',
        f'    ├── <span class="rt-file">QC_REPORT.md / -zh.md</span>            <span class="rt-com" {t("# 中英文质检报告", "# Bilingual QC reports")}</span>',
        f'    ├── <span class="rt-dir">meta/</span>                            <span class="rt-com" {t("# 配置、动作分段与质检结果", "# Config, slices &amp; QC metrics", html=True)}</span>',
        f'    ├── <span class="rt-dir">data_raw_50pt/</span>                   <span class="rt-com" {t("# 动捕与 1,000 Hz 足底力学", "# Mocap &amp; 1,000 Hz foot forces", html=True)}</span>',
        f'    ├── <span class="rt-dir">data_smpl/</span>                       <span class="rt-com" {t("# 50 Hz 通用人体骨骼", "# 50 Hz SMPL human skeleton")}</span>',
        f'    ├── <span class="rt-dir">data_c3d/</span>                        <span class="rt-com" {t("# 标准生物力学文件", "# Standard biomechanics files")}</span>',
        f'    ├── <span class="rt-dir">videos/</span>                          <span class="rt-com" {t("# 30 fps 脱敏参考视频", "# 30 fps head-blurred video")}</span>',
        f'    └── <span class="rt-dir">assets/</span>                          <span class="rt-com" {t("# 关键帧与同步预览", "# Keyframes &amp; sync previews", html=True)}</span>',
    ])

    return f"""
    {sub_nav_bar([
        ("#e2e", "全流程", "Workflow"),
        ("#deliverables", "标注与多格式", "Labels &amp; Formats"),
        ("#gates", "质量门控", "Quality"),
        ("#repo-tree", "仓库目录", "Repository"),
    ], pillar_key="pipeline")}

    <section class="section section-subtle" id="e2e">
      <div class="wrap">
        {section_head('端到端七阶段流程', 'End-to-end 7-stage workflow', '从制定规范到成品发布，七步闭环、自动流转。', 'Seven automated steps from standard to verified release.')}
        <div class="p7-flow">
          {p7_cards}
        </div>
      </div>
    </section>

    <section class="section" id="deliverables">
      <div class="wrap">
        {section_head('标注、多格式与同步回放', 'Labels, formats &amp; live replay', '自动构建六层标签，一次产出四类主流格式并实时同步验真。', 'Six label layers, four standard formats &amp; synchronized visual replay.')}

        <div class="pipe-subblock">
          <div class="pipe-subhead">
            <h3 {t('六层结构化标注（L0–L5）', 'Six-layer labeling (L0–L5)')}</h3>
            <span {t('自动生成 · 兼顾物理真实与训练易用', 'Auto-built · Accurate &amp; train-ready')}</span>
          </div>
          <div class="lcard-grid">
            {l_cards}
          </div>
        </div>

        <div class="pipe-subblock">
          <div class="pipe-subhead">
            <h3 {t('四类标准交付格式', 'Four standard delivery formats')}</h3>
            <span {t('一次采集 · 四模态同步输出', 'One capture · Four synced formats')}</span>
          </div>
          <div class="fmt-grid">
            {fmt_cards}
          </div>
        </div>

        <div class="pipe-subblock" id="live-replay-sec">
          <div class="pipe-subhead">
            <h3 {t('同步数据回放', 'Live synchronized replay')}</h3>
            <span {t('骨架、人体模型、地面测力与脱敏视频实时同步', 'Skeleton, human mesh, ground forces &amp; blurred video in sync')}</span>
          </div>
          {replay_widget_html(lazy=True)}
        </div>
      </div>
    </section>

    <section class="section section-dark" id="gates">
      <div class="wrap">
        {section_head('全链路质量门控（G1–G10）', 'Full-chain quality checks (G1–G10)', '十项物理指标平级核验，自动评定五级质量，不达标直接拦截。', 'Ten equal physical checks that grade every clip and block flawed data.')}

        <div class="grade-scale-bar">
          <span class="gs-caption" {t('五级质量评定（取十项中最弱项）：', '5-tier grading (lowest check):')}</span>
          <div class="gs-pills">
            <span class="gs-chip is-s"><b>S</b> <em {t('标杆', 'Gold')}</em></span>
            <span class="gs-chip is-a"><b>A</b> <em {t('可直接训练', 'Train-ready')}</em></span>
            <span class="gs-chip is-b"><b>B</b> <em {t('良好可用', 'Usable')}</em></span>
            <span class="gs-chip is-c"><b>C</b> <em {t('人工复核', 'Review')}</em></span>
            <span class="gs-chip is-r"><b>Reject</b> <em {t('拦截不入库', 'Blocked')}</em></span>
          </div>
        </div>

        <div class="gate-grid-10">
          {gate_cards}
        </div>
      </div>
    </section>

    <section class="section section-subtle" id="repo-tree">
      <div class="wrap">
        {section_head('标准仓库目录结构', 'Standard repository layout', '与线上 Hugging Face 实仓结构一致，随附防篡改清单。', 'Aligned with our live Hugging Face repository.', f'<a class="text-link" href="https://huggingface.co/datasets/BSR-NIMI/BSR-KINEFORCE" target="_blank" rel="noopener"><span {t("查看 Hugging Face 仓库", "View on Hugging Face")}</span>{ARROW_EXT}</a>')}
        <div class="repo-tree-card">
          <div class="repo-tree-bar">
            <div class="repo-tree-bar-l">
              <span class="repo-tree-dots" aria-hidden="true"><i></i><i></i><i></i></span>
              <span class="repo-tree-title">BSR-NIMI / BSR-KINEFORCE</span>
            </div>
            <button type="button" class="repo-copy-btn" id="copyRepoTree" {t('复制目录树', 'Copy tree')}</button>
          </div>
          <pre class="repo-tree" id="repoTreeCode"><code>{repo_tree_html}</code></pre>
        </div>
        <div class="repo-badges">
          <div><strong {t('防篡改校验', 'Tamper-proof')}</strong><span {t('逐文件完整性可追溯', 'Every file verified')}</span></div>
          <div><strong {t('安全合规', 'Clean &amp; compliant', html=True)}</strong><span {t('自动扫描与清晰授权', 'Automated audit &amp; license', html=True)}</span></div>
          <div><strong {t('多端交付', 'Multi-channel')}</strong><span {t('Hugging Face · GitHub · 离线盘', 'Hugging Face · GitHub · Offline')}</span></div>
        </div>
      </div>
    </section>
    """


def subpage_evaluation_html() -> str:
    flywheel = [
        ("01", "评测发现难例", "Spot edge cases", "定位失稳、打滑与退化短板。", "Pinpoint instability &amp; slip gaps."),
        ("02", "定向复现补采", "Targeted capture", "复现问题场景，定向采集真值。", "Reproduce scenarios for targeted data."),
        ("03", "回流策略训练", "Feed training", "难例数据反哺算法与仿真校准。", "Feed verified hard cases to training."),
        ("04", "同条件复测", "Verify gains", "同工况复测，量化版本真实提升。", "Re-test identically to measure gains."),
    ]
    fw_cards = "\n".join(
        f"""<div class="card fw-card">
              <span class="mod-tag">LOOP {num}</span>
              <h3 {t(tz, te)}</h3>
              <p {t(dz, de, html=True)}</p>
            </div>"""
        for num, tz, te, dz, de in flywheel
    )
    return f"""
    {sub_nav_bar([
        ("#evaluation", "三段式架构", "Architecture"),
        ("#flywheel", "数据飞轮", "Flywheel"),
    ], pillar_key="evaluation")}
    {home_evaluation_html(is_subpage=True)}

    <section class="section section-subtle" id="flywheel">
      <div class="wrap">
        {section_head('迭代支撑与数据飞轮', 'Iteration flywheel', '评测发现问题，数据驱动进化，闭环加速策略收敛。', 'Evaluation surfaces edge cases; targeted data drives faster convergence.')}
        <div class="fw-grid">
          {fw_cards}
        </div>
      </div>
    </section>
    """


def subpage_services_html() -> str:
    return f"""
    {sub_nav_bar([("#data-service", "数据服务", "Data services"), ("#eval-service", "评测服务", "Evaluation services"), ("#live-replay", "实时回放", "Live replay")])}
    <section class="section">
      <div class="wrap">
        <div class="services-duo">
          <article class="svc-card" id="data-service">
            <div class="svc-media svc-media-typo">
              <div class="svc-wordmark">BSR-KineForce</div>
              <div class="svc-spec-line">50 markers · 40 plates · 1,000 Hz · L1–L4</div>
            </div>
            <div class="svc-body">
              <h3 {t('物理真值数据服务', 'Physics ground-truth data')}</h3>
              <p {t('提供 50 点动捕、40 块测力阵、AMASS / SMPL 姿态与脱敏视频真值数据，支持数据集授权与按工况定制采集。', 'Synchronized 50-marker mocap, 40-plate 6D forces, SMPL kinematics &amp; head-blurred RGB via dataset licensing or custom capture.', html=True)}</p>
              <div class="svc-actions">
                <a class="btn btn-blue" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener"><span {t('访问 BSR-KineForce', 'Open BSR-KineForce')}</span>{ARROW_EXT}</a>
                <a class="text-link" href="#contact"><span {t('定制采集', 'Custom capture')}</span>{ARROW_R}</a>
              </div>
            </div>
          </article>

          <article class="svc-card" id="eval-service">
            <div class="svc-media">
              <img src="assets/zones/level.webp" alt="场景化物理实验基地实测现场" decoding="async">
            </div>
            <div class="svc-body">
              <h3 {t('场景化第三方评测', 'On-site third-party evaluation')}</h3>
              <p {t('依托自建 9 大可调物理实验场地，面向整机厂商与研发团队提供客观、可复现的第三方委托评测服务。', 'Objective, repeatable third-party evaluation across 9 reconfigurable physical test zones.')}</p>
              <ul class="bullet-list">
                <li {t('9 大可调物理场地进场实测，覆盖平地、斜坡、楼梯与扰动工况', '9 reconfigurable zones spanning level, slope, stairs & perturbation')}</li>
                <li {t('输出 141 项 NMIT 定量指标报告，原始遥测与同步视频全量可追溯', '141 NMIT quantitative metrics with traceable telemetry & video')}</li>
                <li {t('支撑跨版本算法回归对比与跨机型横向打榜验证', 'Cross-version policy regression & cross-robot benchmarking')}</li>
              </ul>
              <div class="svc-actions">
                <a class="btn btn-dark" href="#contact" {t('预约场地评测', 'Book evaluation')}</a>
                <a class="text-link" href="testbed.html"><span {t('浏览 9 大场地', 'View 9 zones')}</span>{ARROW_R}</a>
              </div>
            </div>
          </article>
        </div>

        <div class="module-gap">
          {replay_widget_html(lazy=True)}
        </div>
      </div>
    </section>
    """


def build_all():
    # 1. HOME PAGE (LRDT Flagship)
    home_main = f"""
    {fullbleed_hero_html()}
    {home_lrdt_pillars_html()}
    {render_inline_contact()}
    """
    render_page("index.html", "home", "佰赛睿", "BSR", home_main, use_fullbleed_hero=True)

    # 2. TESTBED PAGE (Dedicated Subpage Hero — Zero Homepage Duplication)
    zones = [
        ("assets/zones/level.webp", "平面场地", "Level ground", "40 块十字测力阵，捕捉直行、转向与横移足底反力。", "40-plate cross array for straight &amp; turning gait.", "40 块 · 400×400 mm · 1,000 Hz", "40 plates · 400×400 mm · 1,000 Hz"),
        ("assets/zones/ramp.webp", "倾角可调式斜坡", "Adjustable slope", "连续调角坡面配全坡面 2×6 六维测力阵列。", "Continuously adjustable slope with full-deck 2×6 6D plates.", "坡角 0°–30°（≤0.2°）· 12 块 · 可承载 500 kg", "0°–30° (≤0.2°) · 12 plates · 500 kg load"),
        ("assets/zones/stairs.webp", "踏步可调式楼梯", "Adjustable stairs", "10 级电控升降台阶，每级内置双块六维力板。", "10 actuated steps with 20 embedded force plates.", "踏高 80–200 mm（≤1 mm）· 20 块 · 可承载 500 kg", "80–200 mm (≤1 mm) · 20 plates · 500 kg load"),
        ("assets/zones/a_frame.webp", "横向地形（A 型脊线）", "Transverse A-frame", "对称抬升脊线坡面，考核侧倾落脚均衡。", "Symmetrical ridge for lateral foot-placement balance.", "倾角 ±15°（≤0.2°）· 2×6 模块 · 可承载 500 kg", "±15° (≤0.2°) · 2×6 modules · 500 kg load"),
        ("assets/zones/v_channel.webp", "横向地形（V 型谷道）", "Transverse V-channel", "与 A 型一键切换，测量内倾坡面协调与防滑。", "Auto-switched inward valley for slope coordination.", "倾角 ±15° · A/V 一键切换 · 可承载 500 kg", "±15° · A/V auto-switch · 500 kg load"),
        ("assets/zones/m_wave.webp", "纵向地形（M 型波浪）", "Longitudinal M-wave", "6 段交替倾角构成连续波浪路面，考核越峰稳态。", "6 tiltable segments forming continuous wave terrain.", "倾角 ±15°（≤0.2°）· 6 段阵列 · 可承载 500 kg", "Pitch ±15° (≤0.2°) · 6 segments · 500 kg load"),
        ("assets/zones/stepped.webp", "纵向地形（错落阶梯）", "Longitudinal stepped", "6 段独立垂直升降，模拟非结构落差地面。", "6 independent lift stages for uneven ground.", "行程 ≥88 mm（≤1 mm）· M/阶梯切换 · 可承载 500 kg", "Stroke ≥88 mm (≤1 mm) · 500 kg load"),
        ("assets/zones/treadmill.webp", "测力跑台", "Force treadmill", "长时走跑连续测力，支撑续航、能耗与扰动测试。", "Continuous gait kinetics for endurance &amp; CoT.", "连续测力 · 续航 / 能耗 / 扰动", "Continuous GRF · CoT &amp; perturbation"),
        ("assets/zones/lift.webp", "升降台（可调攀越）", "Adjustable lift", "双伺服电动缸精准调高，验证高台攀越与恢复。", "Dual-servo lift for high-step climbing &amp; recovery.", "双伺服电动缸 · 气动机械锁", "Dual servo · Pneumatic lock"),
    ]
    zone_cards = "\n".join(
        f"""<div class="card zone-card">
            <div class="zone-media"><img src="{asset_url(img)}" alt="{tz}" decoding="async"></div>
            <div class="zone-body">
              <h3 {t(tz, te)}</h3>
              <p {t(dz, de, html=True)}</p>
              <div class="zone-spec" {t(sz, se)}</div>
            </div>
          </div>"""
        for img, tz, te, dz, de, sz, se in zones
    )
    testbed_main = f"""
    <section class="page-hero">
      <div class="wrap">
        {render_breadcrumb("场景化实验底座", "Physical testbed", is_lrdt=True)}
        <h1 {t('场景化实验底座', 'Physical testbed')}</h1>
        <p class="lead" {t('以自研计量级测量设备为单元，按能力域组合成场景空间，按需构建完整实验室', 'Built from in-house metrology-grade units, combined by capability domain into scenario spaces to form a complete laboratory on demand')}</p>
        <div class="testbed-hero-media">
          <img src="{asset_url('assets/testbed_overview.webp')}" alt="BSR 9 大可调物理实验底座总览">
        </div>
      </div>
    </section>
    {sub_nav_bar([("#terrains", "可调参实验场景", "Test scenarios"), ("#hardware", "高精度传感设备", "Sensing"), ("index.html#lab", "3D 场景导览", "3D tour")], pillar_key="testbed")}
    <section class="section" id="terrains">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('丰富的可调参实验场景', 'Reconfigurable test scenarios')}</h2>
          </div>
          <a class="text-link" href="index.html#lab"><span {t('在 3D 场景中交互漫游', 'Explore in 3D')}</span>{ARROW_R}</a>
        </div>
        <div class="grid-3">
          {zone_cards}
        </div>
      </div>
    </section>
    <section class="section section-subtle" id="hardware">
      <div class="wrap">
        {section_head('高精度传感设备', 'High-precision sensing', '动捕与测力统一硬件时钟，多模态数据精准同步、每一帧都可追溯。', 'Mocap and force plates locked to one hardware clock, with synchronized multimodal telemetry.')}
        <div class="grid-3">
          <div class="card"><div><h3 {t('1,000 Hz 地面六维测力阵列', '1,000 Hz 6D force plates')}</h3><p {t('全地形覆盖地面力台，量程 2,500/2,500/5,000 N · 精度 ≤0.3% F.S.', 'Full-terrain 6D force plates · Range 2,500/2,500/5,000 N · Accuracy ≤0.3% F.S.')}</p></div></div>
          <div class="card"><div><h3 {t('200 Hz 光学动捕阵列', '200 Hz optical mocap')}</h3><p {t('全域覆盖高速红外动捕相机，空间定位精度 ±0.05 mm。', 'Full-volume high-speed IR mocap cameras with ±0.05 mm spatial precision.')}</p></div></div>
          <div class="card"><div><h3 {t('≤ 1 ms 硬件触发同步', '≤ 1 ms hardware sync')}</h3><p {t('地面测力、动作捕捉、过程视频严格时间对齐，支持机器人状态数据接入。', 'Strict time alignment across ground force, mocap and video, with robot state integration.')}</p></div></div>
        </div>
      </div>
    </section>
    {render_chapter_nav("index.html#lrdt-pillars", "上一级", "Parent", "返回 LRDT 平台总览", "Back to LRDT overview", "pipeline.html", "继续探索 · 02", "Next · 02", "一条高质量数据管线", "High-quality data pipeline")}
    {render_inline_contact()}
    """
    render_page("testbed.html", "testbed", "实验底座 · 佰赛睿", "Testbed · BSR", testbed_main)

    # 3. PIPELINE PAGE
    pipeline_main = f"""
    <section class="page-hero pipe-hero">
      <div class="wrap">
        {render_breadcrumb("一条高质量数据管线", "Data pipeline", is_lrdt=True)}
        <h1 {t('一条高质量数据管线', 'A high-quality data pipeline')}</h1>
        <p class="lead" {t('标准化采集、自动化清洗与严苛质检，交付即拿即用的高质量训练数据。', 'Standardized capture, automated cleaning &amp; strict QA — ready-to-train data.')}</p>
        <div class="pipe-hero-stats">
          <div><strong>07</strong><span {t('流程阶段', 'Stages')}</span></div>
          <div><strong>06</strong><span {t('分层标注', 'Label layers')}</span></div>
          <div><strong>04</strong><span {t('标准格式', 'Formats')}</span></div>
          <div><strong>10</strong><span {t('质量门控', 'Quality checks')}</span></div>
        </div>
      </div>
    </section>
    {subpage_pipeline_html()}
    {render_chapter_nav("testbed.html", "上一章 · 01", "Previous · 01", "场景化实验底座", "Physical testbed", "evaluation.html", "继续探索 · 03", "Next · 03", "一套系统性评价体系", "Evaluation system")}
    {render_inline_contact()}
    """
    render_page("pipeline.html", "pipeline", "数据管线 · 佰赛睿", "Pipeline · BSR", pipeline_main)

    # 4. EVALUATION PAGE
    eval_main = f"""
    <section class="page-hero">
      <div class="wrap">
        {render_breadcrumb("一套系统性评价体系", "Evaluation system", is_lrdt=True)}
        <h1 {t('一套系统性评价体系', 'A systematic evaluation system')}</h1>
        <p class="lead" {t('可测量、可归因、可回归 —— 用统一标尺客观评价机器人运动能力。', 'Measurable, attributable &amp; repeatable — one objective ruler for robot locomotion.')}</p>
      </div>
    </section>
    {subpage_evaluation_html()}
    {render_chapter_nav("pipeline.html", "上一章 · 02", "Previous · 02", "一条高质量数据管线", "Data pipeline", "index.html#lab", "返回 3D 空间", "3D lab", "沉浸式 3D 实验基地导览", "Interactive 3D lab tour")}
    {render_inline_contact()}
    """
    render_page("evaluation.html", "evaluation", "评价体系 · 佰赛睿", "Evaluation · BSR", eval_main)

    # 5. SERVICES PAGE
    services_main = f"""
    <section class="page-hero">
      <div class="wrap">
        {render_breadcrumb("数据服务与评测服务", "Services", is_lrdt=True)}
        <h1 {t('数据服务与评测服务', 'Data &amp; evaluation services', html=True)}</h1>
        <p class="lead" {t('提供 KINEFORCE 物理真值数据授权定制与场景化场地第三方评测服务。', 'KINEFORCE ground-truth datasets and on-site third-party robot evaluation.')}</p>
      </div>
    </section>
    {subpage_services_html()}
    {render_chapter_nav("index.html#lrdt-pillars", "上一级", "Parent", "返回 LRDT 平台总览", "Back to LRDT overview", "testbed.html", "继续探索", "Explore", "场景化实验底座", "Physical testbed")}
    {render_inline_contact()}
    """
    render_page("services.html", "services", "服务 · 佰赛睿", "Services · BSR", services_main)

    # 8. ABOUT PAGE
    about_main = f"""
    <section class="page-hero">
      <div class="wrap">
        {render_breadcrumb("关于我们", "About", is_lrdt=False)}
        <h1 {t('南京佰赛睿智能科技有限公司', 'Nanjing BSR Intelligence Technology Co., Ltd.')}</h1>
        <p class="lead" {t('专注于物理 AI 真值数据供给与机器人客观性能评测。', 'Physics-grounded data and objective evaluation for Physical AI.')}</p>
      </div>
    </section>
    {sub_nav_bar([("#company", "公司简介", "Company"), ("#heritage", "核心积淀", "Heritage"), ("#contact", "合作交流", "Contact")], back_href="index.html", back_zh="官网首页", back_en="Home")}
    <section class="section" id="company">
      <div class="wrap">
        <div class="split">
          <div>
            <h2 {t('国际仿生科学院院士领衔', 'Led by an International Academy of Bionics Academician')}</h2>
            <p class="mt-24" {t('南京佰赛睿智能科技有限公司（简称“BSR智能”）由<strong>国际仿生科学院院士</strong>领衔创办，汇聚机械力学、生物仿生学、机器人及人工智能等领域的国内外高层次专业人才。', 'Nanjing BSR Intelligence Technology Co., Ltd. (BSR Intelligence), founded by an <strong>Academician of the International Academy of Bionics</strong>, brings together top domestic and international talent in mechanics, bionics, robotics, and AI.', html=True)}</p>
            <p class="mt-16" {t('公司依托二十余年在动物运动神经调控、运动力学、反力检测与传感信息处理等方面的技术积累和工程实践，构建了面向运动与操作能力的物理AI真值数据与评测基础设施，服务于具身智能领域技术与产品的研发、评价。', 'Backed by over 20 years of technical expertise and engineering practice in animal motor neural control, biomechanics, reaction-force sensing, and sensor signal processing, BSR builds Physical AI ground-truth data and evaluation infrastructure for embodied locomotion and manipulation, supporting R&amp;D and evaluation across the embodied intelligence industry.', html=True)}</p>
          </div>
          <div class="split-media">
            <img src="{asset_url('assets/about.webp')}" alt="南京佰赛睿智能科技有限公司实验环境" decoding="async">
          </div>
        </div>
      </div>
    </section>
    <section class="section section-subtle" id="heritage">
      <div class="wrap">
        <div class="grid-3">
          <div class="card"><div><h3 {t('二十余年运动力学积淀', '20+ years in biomechanics')}</h3><p {t('深耕高频六维地面反力检测与运动神经调控，夯实底层传感精度。', 'Decades of expertise in 6D force sensing and biomechanics modeling.')}</p></div></div>
          <div class="card"><div><h3 {t('全栈软硬件一体化', 'Full-stack delivery')}</h3><p {t('自主掌握可调物理地形、测力阵列、NMDS 工位与 NMIT 评测软件。', 'In-house mastery of adjustable terrains, force plates, NMDS & NMIT software.')}</p></div></div>
          <div class="card"><div><h3 {t('开放兼容与标准共建', 'Open ecosystem &amp; standards', html=True)}</h3><p {t('兼容 AMASS / SMPL / LeRobot V3，携手权威机构共推行业规范落地。', 'Native AMASS, SMPL & LeRobot V3 support alongside national standard bodies.')}</p></div></div>
        </div>
      </div>
    </section>
    {render_chapter_nav("index.html", "上一级", "Parent", "返回官网首页", "Back to home", "index.html#lab", "继续探索", "Explore", "沉浸式 3D 实验基地", "Interactive 3D lab tour")}
    {render_inline_contact()}
    """
    render_page("about.html", "about", "关于我们 · 佰赛睿", "About · BSR", about_main)

    # 9. NMDS PRODUCT PAGE (Norma Manipulation Data Station)
    nmds_main = f"""
    <section class="nmds-hero">
      <div class="wrap">
        {render_breadcrumb("NMDS 具身操作数据工位", "NMDS", is_lrdt=False)}
        <div class="nmds-hero-grid">
          <div class="nmds-hero-copy">
            <div class="hero-product"><strong>NMDS</strong><span>Norma Manipulation Data Station</span></div>
            <h1 {t('具身操作数据工位', 'Norma Manipulation Data Station')}</h1>
            <p class="lead" {t('一款为具身智能操作技能数据而生的数采与评测设备：以力为测量底座——一切物理交互的媒介都是力，抓握是力、插装是力、翻转也是力。随板六维力传感器预装在被操作对象一侧，融合开关、接触、位移、角度与视频等传感信息同步采集；采集的同时由规则引擎实时回答两个问题——“这份证据能不能用”和“这次操作做没做到”。数据落地即带判定标签，交付即可复现、可重算，导出缺省为 LeRobot V3 格式。', 'A data-capture and evaluation station built for embodied manipulation skills, grounded in force — the medium of every physical interaction, from grasping and insertion to flipping. Object-side 6D force sensors synchronize with switch, contact, displacement, angle, and video streams while a real-time rules engine answers two questions at capture: whether the evidence is valid and whether the operation succeeded. Data lands labeled, reproducible, and recomputable, exported by default in LeRobot V3 format.')}</p>
            <div class="nmds-hero-actions">
              <a class="btn btn-dark" href="#contact" {t('预约产品演示', 'Request a demo')}</a>
            </div>
          </div>
          <div class="nmds-hero-visual">
            <img src="{asset_url('assets/nmds/nmds_hero.webp')}" alt="NMDS 具身操作数据工位" decoding="async">
          </div>
        </div>

        <div class="nmds-facts">
          <div><strong>1,000 Hz</strong><span {t('随板六维力采集', 'Object-side 6D force')}</span></div>
          <div><strong>100 Hz</strong><span {t('状态传感器', 'State sensors')}</span></div>
          <div><strong {t('双轴判定', '2-Axis')}</strong><span {t('采集即带判定标签', 'Auto-labeled at capture')}</span></div>
          <div><strong>LeRobot V3</strong><span {t('默认标准格式导出', 'Default training export')}</span></div>
        </div>
      </div>
    </section>

    <section class="nmds-notice-band" id="nmds-status">
      <div class="wrap">
        <div class="nmds-notice-box">
          <span class="nmds-notice-pill"><i aria-hidden="true"></i><span {t('更多内容暂未开放 · 持续更新中', 'MORE DETAILS COMING SOON')}</span></span>
          <h2 {t('完整技术规格与产品方案即将上线', 'Full specifications &amp; documentation coming soon', html=True)}</h2>
          <p {t('NMDS 具身操作数据工位更多硬件选型、面板体系与实测案例正在整理完善中；如需提前获取产品资料或预约现场演示，欢迎通过下方通道与我们联系。', 'Additional hardware configurations, standardized panel catalogs, and live case studies are being finalized. Contact us below for early briefings or an on-site demo.')}</p>
        </div>
      </div>
    </section>
    {render_chapter_nav("index.html", "上一级", "Parent", "返回官网首页", "Back to home", "index.html#lrdt-pillars", "探索平台", "Explore", "LRDT 运动能力平台", "LRDT locomotion platform")}
    {render_inline_contact()}
    """
    render_page("nmds.html", "nmds", "NMDS 具身操作数据工位 · 佰赛睿", "NMDS · Norma Manipulation Data Station · BSR", nmds_main)


if __name__ == "__main__":
    build_all()
