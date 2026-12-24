# -*- coding: utf-8 -*-
"""
BSR Intelligence Flagship Website Builder (v4.0)
Generates 8 cohesive pages from unified tokens.css + site.css + hero3d.css.
Zero inline style="", zero Unicode arrows, zero duplicate subpage H1/H2.
"""
import hashlib
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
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
        <a class="nav-trigger{cur('lrdt')}"{aria_cur('lrdt')} href="index.html#lab">LRDT</a>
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
        <p {t('“运动能力”物理 AI 真值数据与性能评测平台。', 'The locomotion platform for Physical AI ground truth and performance evaluation.')}</p>
        <a class="text-link" href="index.html#lrdt-pillars"><span {t('了解 LRDT', 'Explore LRDT')}</span>{ARROW_R}</a>
      </div>
      <div class="mega-cols">
        <div>
          <div class="mega-col-title" {t('实验底座', 'Testbed')}</div>
          {pop_link("index.html#lab", "3D 实验室导览", "3D lab tour")}
          {pop_link("testbed.html", "9 大可调物理地形", "9 reconfigurable terrains")}
        </div>
        <div>
          <div class="mega-col-title" {t('数据管线', 'Data pipeline')}</div>
          {pop_link("index.html#live-replay", "同步数据回放", "Live sync replay")}
          {pop_link("pipeline.html", "管线与质量体系", "Pipeline &amp; QA")}
        </div>
        <div>
          <div class="mega-col-title" {t('评测体系', 'Evaluation')}</div>
          {pop_link("index.html#evaluation", "141 项定量指标", "141 metrics")}
          {pop_link("evaluation.html", "行业规范与分析模板", "Standards &amp; templates")}
        </div>
        <div>
          <div class="mega-col-title" {t('更多', 'More')}</div>
          {pop_link("index.html#services", "数据与评测服务", "Services")}
          {pop_link("index.html#about", "关于佰赛睿", "About BSR")}
          {pop_link("#contact", "联系我们", "Contact")}
        </div>
      </div>
    </div>
  </div>

  <div class="mega-body" data-mega="nmds">
    <div class="mega-feature">
      <div>
        <div class="mega-feature-top">
          <span class="mega-feature-code">NMDS</span>
          <span class="mega-status-pill" {t('暂未开放', 'Coming soon')}</span>
        </div>
        <h4 {t('灵巧操作力交互数采与评测平台', 'Dexterous manipulation force-interaction platform')}</h4>
        <p {t('产品专题页正在建设中，敬请期待。', 'The product page is under construction.')}</p>
      </div>
      <div class="mega-feature-actions">
        <a class="text-link" href="nmds.html"><span {t('查看 NMDS 预告', 'NMDS preview')}</span>{ARROW_R}</a>
        <a class="text-link" href="#contact"><span {t('联系我们', 'Contact us')}</span>{ARROW_R}</a>
      </div>
    </div>
  </div>

  <div class="mega-body" data-mega="kineforce">
    <div class="mega-feature">
      <div>
        <div class="mega-feature-top">
          <span class="mega-feature-code">BSR-KineForce</span>
          <span class="mega-status-pill is-live">1,000 Hz</span>
        </div>
        <h4 {t('物理真值多模态运控数据库', 'Physics-grounded multimodal locomotion database')}</h4>
        <p {t('动捕、六维地面力、SMPL 与脱敏视频，全链路硬件锁帧。', 'Frame-locked mocap, 6D ground force, SMPL and privacy-safe video for Physical AI.')}</p>
      </div>
      <div class="mega-feature-actions">
        <a class="text-link" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener"><span {t('访问 BSR-KineForce', 'Open BSR-KineForce')}</span>{ARROW_EXT}</a>
        <a class="text-link" href="services.html#data-service"><span {t('数据服务', 'Data services')}</span>{ARROW_R}</a>
      </div>
    </div>
  </div>
</div>
<div class="nav-scrim" aria-hidden="true"></div>

<div class="mobile-drawer" id="mobileDrawer" aria-label="移动端导航">
  <div class="mob-group expanded">
    <button type="button" class="mob-group-btn"><span>LRDT</span>{ICO_CHEV}</button>
    <div class="mob-links">
      <a href="index.html#lab" {t('3D 实验室导览', '3D lab tour')}</a>
      <a href="testbed.html" {t('场景化实验底座', 'Physical testbed')}</a>
      <a href="pipeline.html" {t('高质量数据管线', 'Data pipeline')}</a>
      <a href="evaluation.html" {t('系统性评测体系', 'Evaluation system')}</a>
      <div class="mob-links-sep" aria-hidden="true"></div>
      <a href="services.html" {t('数据与评测服务', 'Services')}</a>
      <a href="about.html" {t('关于佰赛睿', 'About BSR')}</a>
    </div>
  </div>
  <div class="mob-group">
    <button type="button" class="mob-group-btn"><span>NMDS<em class="mob-badge" {t('暂无', 'Soon')}</em></span>{ICO_CHEV}</button>
    <div class="mob-links">
      <a href="nmds.html" {t('NMDS 预告', 'NMDS preview')}</a>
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
      <p class="lead mt-16" {t('填写研发或检测需求，留言直达工程团队邮箱。', 'Share your project goals directly with BSR engineering.')}</p>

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
          <label for="fScope"><span {t('需求方向', 'Topic')}</span></label>
          <select id="fScope" name="scope">
            <option value="数据服务 / KINEFORCE 授权定制" {t('数据服务 / KINEFORCE 授权与定制采集', 'Data Service / KINEFORCE Licensing & Custom Capture')}</option>
            <option value="第三方场景化场地评测" {t('评测服务 / 场景化实验场地第三方评测', 'Evaluation Service / On-Site Third-Party Testing')}</option>
            <option value="LRTS 腿式机器人性能检测系统" {t('系统方案 / 腿式机器人性能检测系统（LRTS）', 'Turnkey System / Legged Robot Testing (LRTS)')}</option>
            <option value="NMDS 具身操作数据工位" {t('系统方案 / 灵巧操作力交互系统（NMDS）', 'Turnkey System / Manipulation Data Station (NMDS)')}</option>
            <option value="其他合作交流" {t('其他技术合作与学术交流', 'Other Technical & Research Collaboration')}</option>
          </select>
        </div>
        <div class="field field-full">
          <label for="fNotes"><span {t('需求简述（选填）', 'Project details (optional)')}</span></label>
          <textarea id="fNotes" name="notes" placeholder="可简述机型构型、关注工况（斜坡/楼梯/跑台/操作）或预期时间节点…" data-ph-zh="可简述机型构型、关注工况（斜坡/楼梯/跑台/操作）或预期时间节点…" data-ph-en="Briefly describe robot platform, target test zones, or timeline..."></textarea>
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
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/logo.svg" alt="BSR 佰赛睿">
        <p class="footer-mission" {t('围绕 LRDT 运动能力平台与 BSR-KineForce 真值库，构建物理 AI 真值数据与机器人客观性能评测体系。', 'Building physics-grounded data and objective benchmarking platforms for Physical AI.')}</p>
      </div>

      <div>
        <div class="footer-col-title" {t('LRDT 平台', 'LRDT Platform')}</div>
        <ul class="footer-links">
          <li><a href="testbed.html" {t('一个场景化实验底座', 'Physical Testbed')}</a></li>
          <li><a href="pipeline.html" {t('一条高质量数据管线', 'Data Pipeline')}</a></li>
          <li><a href="index.html#live-replay" {t('同步数据回放', 'Live Sync Replay')}</a></li>
          <li><a href="evaluation.html" {t('一套系统性评测体系', 'Evaluation System')}</a></li>
        </ul>
      </div>

      <div>
        <div class="footer-col-title" {t('产品与生态', 'Products &amp; Ecosystem', html=True)}</div>
        <ul class="footer-links">
          <li><a href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener">BSR-KineForce</a></li>
          <li><a href="nmds.html" {t('NMDS（即将上线）', 'NMDS (Coming soon)')}</a></li>
          <li><a href="services.html" {t('数据与评测服务', 'Data &amp; Eval Services', html=True)}</a></li>
        </ul>
      </div>

      <div>
        <div class="footer-col-title" {t('公司', 'Company')}</div>
        <ul class="footer-links">
          <li><a href="about.html#company" {t('关于佰赛睿', 'About BSR')}</a></li>
          <li><a href="about.html#heritage" {t('核心积淀', 'Heritage')}</a></li>
          <li><a href="#contact" {t('开启合作交流', 'Contact')}</a></li>
        </ul>
      </div>

      <div>
        <div class="footer-col-title" {t('资源', 'Resources')}</div>
        <ul class="footer-links">
          <li><a href="evaluation.html#standards" {t('对标行业标准', 'Industry Standards')}</a></li>
          <li><a href="#contact" {t('隐私与保密说明', 'Privacy &amp; NDA', html=True)}</a></li>
        </ul>
      </div>
    </div>

    <div class="footer-bottom">
      <span {t('© 2026 南京佰赛睿智能科技有限公司', '© 2026 Nanjing BSR Intelligence Technology Co., Ltd.')}</span>
      <a class="footer-icp" href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">苏ICP备2026107241号-1</a>
    </div>
  </div>
</footer>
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
  <link rel="preload" href="assets/fonts/noto-sans-sc-subset.woff2" as="font" type="font/woff2" crossorigin>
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
      <img id="room" src="assets/room.webp" alt="">
    </div>
    <div id="shade" aria-hidden="true"></div>

    <section id="intro">
      <div class="hero-product"><strong>LRDT</strong><span {t('运动能力', 'Locomotion')}</span></div>
      <h1 {t('<span class="t-mute">物理 AI </span>真值数据<br><span class="t-mute">与</span>性能评测<span class="t-mute">平台</span>', '<span class="t-mute">Physical AI</span><br>ground truth<span class="t-mute"> &amp;</span><br>performance evaluation', html=True)}</h1>
      <p class="sub" {t('一个场景化实验底座、一条高质量数据管线、一套系统性评测体系，打通物理世界到策略进化的闭环。', 'One physical testbed, one data pipeline and one evaluation system — closing the loop from physical experiments to policy evolution.')}</p>
      <div class="actions">
        <button class="primary" id="tour" type="button">
          <i data-icon="play"></i>
          <span {t('沉浸式导览', 'Guided tour')}</span>
        </button>
        <a class="action-pill" href="#live-replay">
          <span {t('探索数据回放', 'Live replay')}</span>
          <i data-icon="arrowDown"></i>
        </a>
      </div>
    </section>

    <div id="pauseGuide" role="status" aria-live="polite">
      <span class="tour-live-dot" aria-hidden="true"></span>
      <span class="tour-label" {t('导览中', 'Touring')}</span>
      <span class="tour-sep" aria-hidden="true">·</span>
      <strong id="tourSceneName">平面场地</strong>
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
        <h2 id="detailTitle">平面场地</h2>
        <div class="detail-media" id="detailMedia">
          <img id="detailImg" src="assets/zones/level.webp" alt="平面场地实景图">
        </div>
        <p id="detailDesc"></p>
        <div class="detail-specs" id="tech"></div>
        <div class="detail-footer">
          <a class="action" id="detailCta" href="#live-replay">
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
         "9 大可调物理地形，六维测力与光学动捕硬件锁帧，复现真实复杂工况。",
         "Nine reconfigurable terrains with 6D force plates and optical mocap on one clock.",
         "testbed.html", "查看实验底座", "Explore the testbed",
         "assets/shot_2.webp", "可调物理地形实验场地"),
        ("02", "一条高质量数据管线", "One data pipeline",
         "同步采集、物理质检与分层封装，输出可直接用于训练的真值数据。",
         "Synchronized capture, physics QA and layered packaging for training-ready ground truth.",
         "#pipeline", "查看数据管线", "Explore the pipeline",
         "assets/shot_0.jpg", "测力阵列与光学动捕采集现场"),
        ("03", "一套系统性评测体系", "One evaluation system",
         "对齐行业规范，以 141 项定量指标客观标定每一次迭代。",
         "Standards-aligned, with 141 quantitative metrics for every iteration.",
         "#evaluation", "查看评测体系", "Explore evaluation",
         "assets/zones/lift.webp", "升降台攀越评测场景"),
    ]
    cards = "\n".join(f"""
          <article class="pillar-tile">
            <div class="pillar-copy">
              <span class="pillar-num">{num}</span>
              <h3 {t(hz, he)}</h3>
              <p {t(dz, de)}</p>
              <a class="text-link" href="{href}"><span {t(lz, le)}</span>{ARROW_R}</a>
            </div>
            <div class="pillar-media"><img src="{img}" alt="{alt}" decoding="async"></div>
          </article>""" for num, hz, he, dz, de, href, lz, le, img, alt in tiles)
    head = section_head(
        '一个底座，一条管线，<br><span class="t-mute">一套体系。</span>',
        'One testbed. One pipeline.<br><span class="t-mute">One system.</span>',
        'LRDT 是面向具身机器人“运动能力”的物理 AI 真值数据与性能评测平台。',
        'LRDT is the Physical AI ground-truth and evaluation platform for embodied locomotion.',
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
# HOMEPAGE SECTIONS (v4.0 Non-PPT Architectural Showcase)
# ==========================================================================
def home_pipeline_html() -> str:
    cols = [
        ("端到端流程", "End-to-end flow", [
            ("同步采集", "Synchronized capture"), ("坐标系统一", "Unified coordinates"),
            ("异常清理", "Anomaly cleaning"), ("多格式封装", "Multi-format packaging"),
            ("物理质检", "Physics QA"), ("校验发布", "Verified release")]),
        ("质量体系", "Quality system", [
            ("跨模态时空对齐", "Cross-modal alignment"), ("运动学保真度", "Kinematic fidelity"),
            ("六维力与接触验证", "6D force &amp; contact"), ("接触动力学验证", "Contact dynamics"),
            ("参数化人体拟合精度", "Parametric body fit"), ("输出数据格式验证", "Output format check")]),
        ("数据分层", "Data layers", [
            ("运动学骨架", "Kinematic skeleton"), ("6 维地面力与 CoP", "6D GRF &amp; CoP"),
            ("SMPL / AMASS 对齐", "SMPL / AMASS alignment"), ("任务语义与视频", "Task semantics &amp; video"),
            ("质量报告", "Quality report")]),
    ]
    col_html = "\n".join(
        f"""<div class="pipe-col">
            <h3 class="pipe-col-title" {t(cz, ce)}</h3>
            <ol class="pipe-list">
              {''.join(f'<li><b>{i + 1:02d}</b><span {t(z, e, html=True)}</span></li>' for i, (z, e) in enumerate(items))}
            </ol>
          </div>"""
        for cz, ce, items in cols)
    head = section_head(
        '一条高质量数据管线', 'A high-quality data pipeline',
        '硬件锁帧的多模态采集，经物理质检与分层封装，交付可直接用于训练与评测的真值数据。',
        'Frame-locked multimodal capture, physics QA and layered packaging — ground truth ready for training and evaluation.',
        f'<a class="text-link" href="pipeline.html"><span {t("完整管线规范", "Full pipeline spec")}</span>{ARROW_R}</a>')
    return f"""
    <section class="section section-subtle" id="pipeline">
      <div class="wrap">
        {head}
        <div class="reveal reveal-d1">
          {replay_widget_html(lazy=True)}
        </div>
        <div class="pipe-cols reveal reveal-d2">
          {col_html}
        </div>
      </div>
    </section>
    """


def home_evaluation_html() -> str:
    domains = [
        ("gait", "一、步态表现", "1. Gait", 46, "60%",
         "步态运动学与动力学评估", "Gait kinematics & kinetics",
         "结合高速动捕与足底六维力双峰曲线，量化双足与四足在平地、斜坡、楼梯及复杂地形下的协调性、对称性与速度跟踪误差。",
         "Quantifies coordination, stride symmetry, and velocity tracking across flat, ramp, stairs, and rough terrains.",
         [("01", "步频 / 步长偏差与速度跟踪误差", "Cadence, stride & velocity error", "v_err"),
          ("02", "支撑冲量对称性指数", "Stance impulse symmetry", "SI"),
          ("03", "步态相位协调指数", "Phase coordination index", "PCI / Δφ"),
          ("04", "Fz 双峰冲量曲线与最大爬坡坡度", "Fz dual-peak GRF & max slope", "Fz_peak")],
         ["GB/T 44251-2024", "ISO 18646-5"]),
        ("endurance", "二、续航能力", "2. Endurance", 9, "12%",
         "连续续航与工况达成度评估", "Continuous endurance & range",
         "在跑台与可调坡道条件下连续实测静立待机、空载及额定负载续航里程，追踪电量下降末期的步态漂移。",
         "Continuous range validation under unloaded, loaded, and sloped walking while tracking low-battery gait drift.",
         [("01", "单次满电连续行走里程与时长", "Single-charge range & duration", "D_max"),
          ("02", "静立平衡待机保持时长", "Static standing endurance", "T_idle"),
          ("03", "标称续航里程实测达成率", "Nominal range achievement rate", "η_range"),
          ("04", "低电末期步态稳定性漂移量", "Low-battery gait drift", "Δ_gait")],
         ["CR-4-05-2026", "GB/T 48317.4-2026"]),
        ("energy", "三、能耗效率", "3. Energy", 9, "12%",
         "运输代价与绿色能效分级", "Cost of transport & grading",
         "同步采集整机电压电流与机械做功功率，计算全速段运输代价 CoT，并按团体标准完成能效分级评定。",
         "Synchronizes bus power and mechanical output to compute Cost of Transport (CoT) and efficiency grades.",
         [("01", "整机与净运输代价", "Total & net cost of transport", "CoT"),
          ("02", "能效与绿色分级评定", "Energy efficiency grading", "T/CMIF 304"),
          ("03", "静立底耗功耗与行进峰值功率", "Standby baseline & peak power", "P_peak"),
          ("04", "机械功与电功率综合转换效率", "Electro-mechanical efficiency", "η_em")],
         ["T/CMIF 304", "ASTM WK86916"]),
        ("durability", "四、长时耐久", "4. Durability", 4, "5%",
         "长时连续运行可靠性与热漂移", "Long-horizon reliability & thermal drift",
         "面向整机量产可靠性验证，统计长周期跑台测试下的首次无故障里程、百小时停机频次与关节温升步态退化。",
         "Production reliability testing measuring MTBF run length, stops per 100h, and thermal gait degradation.",
         [("01", "首次非计划停机连续行走里程", "First-stop continuous mileage", "MTBF"),
          ("02", "百小时平均故障 / 失稳停机率", "Fault stops per 100 hours", "λ_100h"),
          ("03", "试验前后运动学基准对比偏差", "Pre / post baseline deviation", "Δ_base"),
          ("04", "关节温升过程步态动态漂移", "Thermal operating gait drift", "Δ_therm")],
         ["GB/T 38124-2019", "ISO/TS 25213"]),
        ("payload", "五、负载稳定", "5. Payload", 5, "6%",
         "对称与偏置负载运动稳定性", "Symmetric & offset payload stability",
         "考核整机在肩背与胸前对称配重及单侧偏心载荷下的最大通过坡度、横向偏移量及支撑反力重分配特性。",
         "Validates loaded slope capability, lateral path drift, and 6D force redistribution under offset loads.",
         [("01", "平地稳定行进最大对称负载", "Max flat symmetric payload", "M_sym"),
          ("02", "额定负载下最大稳定爬坡角度", "Loaded max stable slope", "θ_load"),
          ("03", "单侧偏置载荷极限耐受质量", "Max offset load tolerance", "M_off"),
          ("04", "偏心载荷引起的横向航向漂移", "Offset-induced lateral drift", "Δ_yaw")],
         ["GB/T 44251-2024", "CR-4-05-2026"]),
        ("disturbance", "六、抗干扰恢复", "6. Disturbance", 4, "5%",
         "动态扰动耐受与平衡恢复", "Perturbation tolerance & recovery",
         "利用跑台可控带速阶跃突变与可复现冲击施加，记录机器人在跌倒边界内的恢复时间、调整步数与足底实受冲量。",
         "Measures recovery time, recovery steps, and measured impulse under repeatable belt-speed perturbations.",
         [("01", "连续可恢复带速突变最大阈值", "Max recoverable belt step", "Δv_max"),
          ("02", "受扰至重回稳态步态恢复时间", "Steady-state recovery time", "T_rec"),
          ("03", "平衡重构所需调节支撑步数", "Recovery step count", "N_step"),
          ("04", "测力阵实测地面冲击与水平冲量", "Measured ground impact impulse", "J_imp")],
         ["ISO 18646-5", "NMIT-Disturbance"]),
    ]

    nav_btns = "\n".join(
        f'<button type="button" class="eval-tab{" active" if idx == 0 else ""}" role="tab" aria-selected="{"true" if idx == 0 else "false"}" data-eval-tab="{k}"><span {t(z, e)}</span><em>{cnt}</em></button>'
        for idx, (k, z, e, cnt, *_) in enumerate(domains)
    )

    panes = []
    for idx, (k, _, _, cnt, pct, tz, te, dz, de, rows, stds) in enumerate(domains):
        row_html = "\n".join(
            f'<div class="eval-metric-row"><b>{num}</b><span class="eval-metric-name" {t(rz, re)}</span><span class="eval-metric-sym">{sym}</span></div>'
            for num, rz, re, sym in rows
        )
        std_html = "\n".join(f'<span class="eval-std-tag">{s}</span>' for s in stds)
        panes.append(f"""
            <div class="eval-pane{' active' if idx == 0 else ''}" data-eval-pane="{k}">
              <div class="eval-pane-head">
                <h3 {t(tz, te)}</h3>
                <span class="eval-pane-count"><span {t(f'{cnt} / 77 条具身指标 · ', f'{cnt} / 77 embodied · ')}</span><strong>{pct}</strong></span>
              </div>
              <div class="eval-bar-track"><div class="eval-bar-fill" data-pct="{pct}"></div></div>
              <p class="eval-pane-desc" {t(dz, de)}</p>
              <div class="eval-metric-list">
                {row_html}
              </div>
              <div class="eval-pane-std">
                <span class="eval-std-label" {t('对标规范', 'Standards')}</span>
                {std_html}
              </div>
            </div>""")

    return f"""
    <section class="section section-dark" id="evaluation">
      <div class="wrap">
        {section_head('一套系统性评测体系', 'A systematic evaluation system', '对齐国内外行业规范，以 141 项定量指标与 12 套分析模板，客观标定每一次迭代。', 'Aligned with national and international standards — 141 quantitative metrics and 12 analysis templates for every iteration.', f'<a class="text-link" href="evaluation.html"><span {t("完整指标与模板", "Full metrics &amp; templates", html=True)}</span>{ARROW_R}</a>')}

        <div class="eval-kpi-row reveal reveal-d1">
          <div class="eval-kpi"><strong data-count-to="141">141</strong><span {t('项 NMIT 定量指标', 'NMIT quantitative metrics')}</span></div>
          <div class="eval-kpi"><strong data-count-to="12">12</strong><span {t('套通用分析模板', 'Analysis templates')}</span></div>
          <div class="eval-kpi"><strong data-count-to="8" data-count-suffix="+">8+</strong><span {t('项国内外行业规范', 'Industry standards')}</span></div>
        </div>

        <div class="eval-bench reveal reveal-d1">
          <div class="eval-nav" role="tablist">
            <span class="eval-indicator" id="evalIndicator" aria-hidden="true"></span>
            {nav_btns}
          </div>
          <div class="eval-stage">
            {"".join(panes)}
          </div>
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
              <p {t('BSR-KineForce 汇集动捕、六维地面力、SMPL / AMASS 与脱敏视频的硬件锁帧真值，支持数据库授权与按工况定制采集。', 'BSR-KineForce brings frame-locked mocap, 6D ground force, SMPL / AMASS and privacy-safe video, via licensing or custom capture.')}</p>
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
            <img src="assets/about.webp" alt="佰赛睿物理实验环境" decoding="async">
          </div>
          <div class="about-copy reveal reveal-d1">
            <h2 {t('关于佰赛睿', 'About BSR')}</h2>
            <p {t('南京佰赛睿智能科技有限公司由<strong>国际仿生科学院院士</strong>领衔创办，依托二十余年运动力学与六维反力检测积累，打造软硬件一体化的具身智能真值数采与评测平台。', 'Founded by an <strong>Academician of the International Academy of Bionics</strong>, BSR builds integrated ground-truth capture and evaluation platforms on 20+ years of biomechanics research.', html=True)}</p>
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
def sub_nav_bar(items: list[tuple[str, str, str]]) -> str:
    links = "\n".join(
        f'<a href="{href}"{" class=\"active\"" if i == 0 else ""} {t(zh, en)}</a>'
        for i, (href, zh, en) in enumerate(items)
    )
    return f"""
    <nav class="sub-nav-bar" aria-label="页内导航">
      <div class="wrap sub-nav-inner">
        {links}
      </div>
    </nav>
    """


def subpage_pipeline_html() -> str:
    steps = [
        ("01", "同步采集", "Capture"),
        ("02", "坐标对齐", "Align"),
        ("03", "异常清理", "Clean"),
        ("04", "多格式封装", "Package"),
        ("05", "物理质检", "Physics QA"),
        ("06", "校验发布", "Release"),
    ]
    step_cards = "\n".join(
        f'<div class="pipe-node"><span>{num}</span><strong {t(zh, en)}</strong></div>'
        for num, zh, en in steps
    )
    return f"""
    {sub_nav_bar([("#e2e", "端到端链路", "6-stage flow"), ("#qa", "六维物理质检", "Physics QA"), ("#layers", "五层数据交付", "Data layers"), ("#live-replay", "实时回放", "Live replay")])}
    <section class="section section-subtle" id="e2e">
      <div class="wrap">
        <h2 {t('端到端处理链路', 'End-to-end processing pipeline')}</h2>
        <div class="pipe-flow">
          {step_cards}
        </div>

        <div class="editorial-split-2">
          <article id="qa">
            <h3 {t('六维物理质量体系', 'Six-dimension physics QA')}</h3>
            <ul class="bullet-list">
              <li {t('毫秒级跨模态硬件时空对齐', 'Sub-ms cross-modal hardware sync')}</li>
              <li {t('标记点保真与四元数平滑核验', 'Kinematic fidelity & dropout checks')}</li>
              <li {t('左右足接触相位与跨板六维力验证', '6D contact phase & straddle validation')}</li>
              <li {t('足底滑移与全身动力学闭合校验', 'Foot slip & inverse dynamics closure')}</li>
              <li {t('50 点实测至 SMPL 拟合精度核验', '50-marker to SMPL fit QA')}</li>
              <li {t('Parquet / NPZ / LeRobot V3 一致性检验', 'Parquet / NPZ / LeRobot V3 schema check')}</li>
            </ul>
          </article>

          <article id="layers">
            <h3 {t('五层标准数据交付', 'Five standardized data layers')}</h3>
            <ul class="bullet-list">
              <li {t('运动学骨架：全身位姿、速度与关节状态', 'Kinematic skeleton: whole-body pose & joint states')}</li>
              <li {t('地面六维力：40 块测力板 1,000 Hz 力与 CoP', '6D ground force: 1,000 Hz wrenches & CoP')}</li>
              <li {t('SMPL / AMASS：参数化体型与网格表达', 'SMPL / AMASS: parametric body mesh alignment')}</li>
              <li {t('任务语义与视频：动作分段与头部脱敏视频', 'Semantics & video: action labels & head-blurred RGB')}</li>
              <li {t('质量报告：L1–L4 质控等级与误差统计', 'Quality report: L1–L4 QA grades & error logs')}</li>
            </ul>
          </article>
        </div>

        <div class="module-gap">
          {replay_widget_html(lazy=True)}
        </div>
      </div>
    </section>
    """


def subpage_evaluation_html() -> str:
    return f"""
    {sub_nav_bar([("#standards", "行业标准", "Standards"), ("#nmit", "NMIT 指标", "NMIT metrics"), ("#matrix", "指标维度表", "Metric matrix")])}
    <section class="section" id="standards">
      <div class="wrap">
        <div class="editorial-cols-3">
          <div class="editorial-col">
            <h3 {t('行业标准对齐', 'Industry standards')}</h3>
            <p {t('测试工况与指标口径严格兼容国家标准、团标与国际标准。', 'Test protocols aligned with national and international standards.')}</p>
            <div class="tag-row">
              <span class="tag">GB/T 44251-2024</span>
              <span class="tag">GB/T 48317.4-2026</span>
              <span class="tag">GB/T 38124-2019</span>
              <span class="tag">T/CMIF 304</span>
              <span class="tag">CR-4-05-2026</span>
              <span class="tag">ISO 18646-5</span>
              <span class="tag">ISO/TS 25213</span>
              <span class="tag">ASTM WK86916</span>
            </div>
          </div>

          <div class="editorial-col" id="nmit">
            <h3 {t('NMIT 指标与分析模板', 'NMIT metrics &amp; templates', html=True)}</h3>
            <p {t('包含具身 77 条与人体 64 条定量指标，配套 SI 对称性、PCI 相位、CoT 运输代价等 12 套通用分析模板。', '141 metrics (77 embodied + 64 human) with 12 reusable mathematical analysis templates (SI, PCI, CoT).')}</p>
          </div>

          <div class="editorial-col" id="leaderboard">
            <h3 {t('行业打榜与机器人检测', 'Leaderboards &amp; testing', html=True)}</h3>
            <p {t('在同一物理工况下开展跨机型横向打榜与跨版本回归测评，客观呈现迭代增益。', 'Apples-to-apples cross-robot leaderboards and version regression under identical physical conditions.')}</p>
          </div>
        </div>

        <div class="module-gap table-scroll" id="matrix">
          <table class="spec-table">
            <thead>
              <tr>
                <th {t('NMIT 具身评价维度（77 条）', 'NMIT embodied dimension (77 metrics)')}</th>
                <th class="col-num" {t('指标数', 'Count')}</th>
                <th {t('核心指标与模板', 'Key metrics &amp; templates', html=True)}</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td {t('一、步态', '1. Gait')}</td>
                <td class="col-num">46</td>
                <td {t('步频/步长偏差、支撑冲量 SI、相位 Δφ、Fz 双峰、速度误差与最大爬坡坡度', 'Cadence, step SI, phase Δφ, Fz peaks, velocity error & max slope')}</td>
              </tr>
              <tr>
                <td {t('二、续航', '2. Endurance')}</td>
                <td class="col-num">9</td>
                <td {t('行走里程/时长、静立待机、带载/坡道续航、标称达成率与低电步态漂移', 'Walking range, standby endurance, nominal rate & low-battery drift')}</td>
              </tr>
              <tr>
                <td {t('三、能耗', '3. Energy efficiency')}</td>
                <td class="col-num">9</td>
                <td {t('运输代价 CoT、T/CMIF 304 能效与绿色分级、净 CoT、底耗与峰值电功率', 'Cost of Transport (CoT), T/CMIF 304 grading, standby & peak power')}</td>
              </tr>
              <tr>
                <td {t('四、耐久', '4. Durability')}</td>
                <td class="col-num">4</td>
                <td {t('首次停机连续行走量、百小时故障率、试验前后及运行中步态漂移', 'Continuous run length, stops/100h & thermal gait drift')}</td>
              </tr>
              <tr>
                <td {t('五、负载', '5. Payload')}</td>
                <td class="col-num">5</td>
                <td {t('最大对称负载、负载稳定坡度、最大偏置负载与横向漂移', 'Max symmetric payload, loaded slope, offset load & drift')}</td>
              </tr>
              <tr>
                <td {t('六、抗干扰', '6. Disturbance')}</td>
                <td class="col-num">4</td>
                <td {t('连续可恢复带速突变阈值、恢复时间、恢复步数与实受冲量', 'Max belt perturbation, recovery time, steps & impulse')}</td>
              </tr>
            </tbody>
          </table>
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
              <p {t('提供 50 点动捕、40 块测力阵、AMASS / SMPL 姿态与脱敏视频真值数据，支持数据库授权与按工况定制采集。', 'Frame-locked 50-marker mocap, 40-plate 6D forces, SMPL kinematics & head-blurred RGB via licensing or custom capture.')}</p>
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
    {home_pipeline_html()}
    {home_evaluation_html()}
    {home_services_html()}
    {home_about_html()}
    {render_inline_contact()}
    """
    render_page("index.html", "home", "佰赛睿", "BSR", home_main, use_fullbleed_hero=True)

    # 2. TESTBED PAGE (Dedicated Subpage Hero — Zero Homepage Duplication)
    zones = [
        ("assets/zones/level.webp", "平面场地", "Level ground", "40 块十字测力阵列，同步捕捉直行、转向与横移全身动捕与足底反力。", "40-plate cross array capturing 1,000 Hz straight and turning gait kinetics.", "40 块 · 400×400 mm · 1,000 Hz / 200 Hz", "40 plates · 400×400 mm · 1,000 Hz / 200 Hz"),
        ("assets/zones/ramp.webp", "倾角可调式斜坡", "Adjustable slope", "3000×2000 mm 坡面与过渡平台，居中布置 2×6 六维测力阵列。", "3000×2000 mm slope deck with centered 2×6 6D force array.", "坡角 0°–30°（≤0.2°）· 12 块 500×500 mm · 500 kg", "0°–30° (≤0.2°) · 12 plates 500×500 mm · 500 kg"),
        ("assets/zones/stairs.webp", "踏步高度可调式楼梯", "Adjustable stairs", "9 级有效台阶与顶部过渡平台，每级嵌入 2 块六维测力板。", "9 actuated steps + top landing with 18 embedded force plates.", "踏高 80–200 mm（≤1 mm）· 18 块 400×400 mm · 500 kg", "80–200 mm (≤1 mm) · 18 plates 400×400 mm · 500 kg"),
        ("assets/zones/a_frame.webp", "横向地形（A 型脊线）", "Transverse A-frame", "2×6 模块阵列对称抬升构成脊线坡面，考核侧倾落脚均衡。", "Symmetrical outward ridge built from 2×6 tiltable modules.", "倾角 -15°–+15°（≤0.2°）· 500×500 mm · 500 kg", "±15° (≤0.2°) · A/V auto-switch · 500 kg/module"),
        ("assets/zones/v_channel.webp", "横向地形（V 型谷道）", "Transverse V-channel", "与 A 型一键自动切换，两侧抬升测量内倾坡面协调与滑移。", "Auto-switched inward valley corridor with split 6D sensing.", "倾角 -15°–+15° · 2×6 模块 500×500 mm · 500 kg", "±15° · 2×6 500×500 mm modules · 500 kg/module"),
        ("assets/zones/m_wave.webp", "纵向地形（M 型波浪）", "Longitudinal M-wave", "6 段测力阵交替倾角构成连续三峰波浪路面，考核越峰稳态。", "6 longitudinal tiltable segments forming a triple-peak wave.", "倾角 -15°–+15°（≤0.2°）· 6 段 2×6 阵列 · 500 kg", "Pitch ±15° (≤0.2°) · M/Stepped switch · 500 kg/module"),
        ("assets/zones/stepped.webp", "纵向地形（错落阶梯）", "Longitudinal stepped", "与 M 型一键切换水平多级阶梯，6 段独立升降模拟非结构地面。", "Auto-switched 6-stage level stepped array for uneven ground.", "行程 ≥88 mm（≤1 mm）· 500×500 mm · 500 kg", "Stroke ≥88 mm (≤1 mm) · 500×500 mm · 500 kg/module"),
        ("assets/zones/treadmill.webp", "测力跑台", "Force treadmill", "持续采集长时走跑步态，支持续航、CoT 能耗、耐久与扰动测试。", "Continuous gait kinetics for endurance, CoT & perturbation trials.", "连续走跑测力 · CoT 与长时耐久评估", "Continuous GRF · CoT & endurance evaluation"),
        ("assets/zones/lift.webp", "升降台（可调攀越）", "Adjustable lift platform", "双伺服电动缸精确调节攀越高度，验证高台攀越与安全恢复。", "Dual-servo lift with pneumatic lock for high-step recovery.", "双伺服电动缸 · 上下限位 · 气动机械锁", "Dual servo actuators · Limit switches · Pneumatic lock"),
    ]
    zone_cards = "\n".join(
        f"""<div class="card zone-card">
            <div class="zone-media"><img src="{img}" alt="{tz}" decoding="async"></div>
            <div class="zone-body">
              <h3 {t(tz, te)}</h3>
              <p {t(dz, de)}</p>
              <div class="zone-spec" {t(sz, se)}</div>
            </div>
          </div>"""
        for img, tz, te, dz, de, sz, se in zones
    )
    testbed_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('场景化实验底座', 'Physical testbed')}</h1>
        <p class="lead" {t('9 大可调物理实验场地与高频六维测力、光学动捕硬件锁帧融合，覆盖从平地到复杂非结构地形的全维度实测。', '9 reconfigurable physical test zones synchronized with 6D force plates and optical mocap.')}</p>
        <div class="testbed-hero-media">
          <img src="assets/room.webp" alt="BSR 9 大可调物理实验底座总览">
        </div>
      </div>
    </section>
    {sub_nav_bar([("#terrains", "9 大可调地形", "9 test zones"), ("#hardware", "核心传感硬件", "Core hardware"), ("index.html#lab", "进入 3D 导览", "Interactive 3D")])}
    <section class="section" id="terrains">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('9 大可调物理地形', '9 reconfigurable terrains')}</h2>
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
        {section_head('核心传感硬件', 'Core sensing hardware', '测力、动捕与视频统一硬件时钟，每一帧都可追溯。', 'Force, mocap and video on one hardware clock — every frame traceable.')}
        <div class="grid-3">
          <div class="card"><div><h3 {t('1,000 Hz 地面六维测力阵列', '1,000 Hz 6D force plates')}</h3><p {t('40 块嵌入式测力板 · 量程 2,500/2,500/5,000 N · 精度 ≤0.3% F.S.', '40 plates · 2,500/2,500/5,000 N · Accuracy ≤0.3% F.S.')}</p></div></div>
          <div class="card"><div><h3 {t('200 Hz 光学动捕阵列', '200 Hz optical mocap')}</h3><p {t('46 台高速红外动捕相机环绕覆盖，空间定位精度 ±0.05 mm。', '46 high-speed IR cameras with ±0.05 mm spatial precision.')}</p></div></div>
          <div class="card"><div><h3 {t('≤ 1 ms 硬件触发同步', '≤ 1 ms hardware sync')}</h3><p {t('测力、动捕、过程视频与机器人状态总线统一硬件时间锁帧。', 'Force, mocap, RGB & robot bus locked on one clock.')}</p></div></div>
        </div>
      </div>
    </section>
    {render_inline_contact()}
    """
    render_page("testbed.html", "testbed", "实验底座 · 佰赛睿", "Testbed · BSR", testbed_main)

    # 3. PIPELINE PAGE
    pipeline_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('高质量数据管线', 'High-quality data pipeline')}</h1>
        <p class="lead" {t('端到端自动化处理、六维物理质量体系、五层数据交付与实时同步回放。', '6-stage processing, 6 physics QA pillars, 5 standardized layers, and live sync replay.')}</p>
      </div>
    </section>
    {subpage_pipeline_html()}
    {render_inline_contact()}
    """
    render_page("pipeline.html", "pipeline", "数据管线 · 佰赛睿", "Pipeline · BSR", pipeline_main)

    # 4. EVALUATION PAGE
    eval_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('系统性定量性能评价体系', 'Systematic performance evaluation')}</h1>
        <p class="lead" {t('对齐国内外行业规范，融合 NMIT 141 项指标与 12 套分析模板。', 'Standards-aligned evaluation with 141 NMIT metrics and 12 analysis templates.')}</p>
      </div>
    </section>
    {subpage_evaluation_html()}
    {render_inline_contact()}
    """
    render_page("evaluation.html", "evaluation", "评价体系 · 佰赛睿", "Evaluation · BSR", eval_main)

    # 5. SERVICES PAGE
    services_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('数据服务与评测服务', 'Data &amp; evaluation services', html=True)}</h1>
        <p class="lead" {t('提供 KINEFORCE 物理真值数据授权定制与场景化场地第三方评测服务。', 'KINEFORCE ground-truth datasets and on-site third-party robot evaluation.')}</p>
      </div>
    </section>
    {subpage_services_html()}
    {render_inline_contact()}
    """
    render_page("services.html", "services", "服务 · 佰赛睿", "Services · BSR", services_main)

    # 8. ABOUT PAGE
    about_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('南京佰赛睿智能科技有限公司', 'Nanjing BSR Intelligence Technology Co., Ltd.')}</h1>
        <p class="lead" {t('专注于物理 AI 真值数据供给与机器人客观性能评测。', 'Physics-grounded data and objective evaluation for Physical AI.')}</p>
      </div>
    </section>
    {sub_nav_bar([("#company", "公司简介", "Company"), ("#heritage", "核心积淀", "Heritage"), ("#contact", "合作交流", "Contact")])}
    <section class="section" id="company">
      <div class="wrap">
        <div class="split">
          <div>
            <h2 {t('国际仿生科学院院士领衔', 'Led by an International Academy of Bionics Academician')}</h2>
            <p class="mt-24" {t('由<strong>国际仿生科学院院士</strong>领衔创办，汇聚机械力学、仿生学、机器人与人工智能领域研发人才。', 'Founded by an <strong>Academician of the International Academy of Bionics</strong>, uniting experts in mechanics, bionics, robotics, and AI.', html=True)}</p>
            <p class="mt-16" {t('依托二十余年运动力学与反力检测积累，构建软硬件一体化真值数采与评测体系，打通具身运动与操作闭环。', 'Backed by 20+ years in biomechanics and reaction-force sensing, BSR delivers integrated hardware-software platforms for embodied locomotion and manipulation.')}</p>
          </div>
          <div class="split-media">
            <img src="assets/about.webp" alt="南京佰赛睿智能科技有限公司实验环境" decoding="async">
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
    {render_inline_contact()}
    """
    render_page("about.html", "about", "关于我们 · 佰赛睿", "About · BSR", about_main)

    # 9. NMDS COMING-SOON PLACEHOLDER PAGE
    nmds_main = f"""
    <section class="nmds-soon-hero">
      <div class="wrap">
        <div class="nmds-soon-inner">
          <span class="nmds-soon-badge"><i aria-hidden="true"></i><span {t('NMDS · 暂未开放', 'NMDS · COMING SOON')}</span></span>
          <h1 {t('NMDS<br>灵巧操作力交互平台', 'NMDS<br>Dexterous Manipulation Platform', html=True)}</h1>
          <p class="lead" {t('独立产品专题页正在建设中，敬请期待。当前已面向中国信通院等机构完成 NMDS 具身操作数据工位工程交付，以力为测量底座，实现采集即标注与 LeRobot V3 原生导出。', 'Dedicated product portal under construction. Turnkey NMDS manipulation data stations are already deployed at CAICT with force-grounded sensing and native LeRobot V3 export.')}</p>
          <div class="nmds-soon-actions">
            <a class="btn btn-dark" href="index.html" {t('返回 LRDT 平台', 'Back to LRDT')}</a>
            <a class="btn btn-ghost" href="#contact" {t('联系我们', 'Contact us')}</a>
          </div>
          <div class="nmds-soon-facts">
            <div><strong>1,000 Hz</strong><span {t('对象侧六维力采样', 'Object-side 6D force')}</span></div>
            <div><strong>100 Hz</strong><span {t('状态传感与实时规则打标', 'State sensing &amp; auto-QA', html=True)}</span></div>
            <div><strong>LeRobot V3</strong><span {t('多模态数据集原生导出', 'Native dataset export')}</span></div>
          </div>
        </div>
      </div>
    </section>
    {render_inline_contact()}
    """
    render_page("nmds.html", "nmds", "NMDS（即将上线）· 佰赛睿", "NMDS (Coming Soon) · BSR", nmds_main)


if __name__ == "__main__":
    build_all()
