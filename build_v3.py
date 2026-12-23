"""
Build BSR v3.3 Multi-Page Corporate Website — Editorial Minimalist Edition
- Clean Apple-grade hierarchy: bold large titles, generous whitespace, zero eyebrow/badge clutter, concise high-impact copy.
- 7 Top Nav tabs + Hover Mega-Menu + Full-bleed Pure-White 3D Hero with feathered blur splash.
"""
from pathlib import Path
import hashlib

OUT_DIR = Path(r"d:\桌面\antigravity_test\bsr-v3")


def asset_url(rel: str) -> str:
    p = OUT_DIR / rel
    v = hashlib.md5(p.read_bytes()).hexdigest()[:8] if p.exists() else "1"
    return f"{rel}?v={v}"


def t(zh: str, en: str, html: bool = False) -> str:
    zh_e = zh.replace('"', "&quot;")
    en_e = en.replace('"', "&quot;")
    extra = ' data-html="1"' if html else ""
    return f'data-zh="{zh_e}" data-en="{en_e}"{extra}>{zh}'


def render_header(active_key: str) -> str:
    def cur(k: str) -> str:
        return " current" if active_key == k else ""

    caret = '<svg class="nav-caret" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2.5 4.5L6 8l3.5-3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    return f"""
<header class="site-header" id="siteHeader">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="BSR 佰赛睿">
      <img src="assets/logo.svg" alt="BSR 佰赛睿">
    </a>

    <nav class="nav-primary" aria-label="主导航">
      <div class="nav-item" data-mega="testbed">
        <a class="nav-trigger{cur('testbed')}" href="index.html#lab"><span {t('实验底座', 'Testbed')}</span>{caret}</a>
      </div>
      <div class="nav-item" data-mega="pipeline">
        <a class="nav-trigger{cur('pipeline')}" href="index.html#pipeline"><span {t('数据管线', 'Pipeline')}</span>{caret}</a>
      </div>
      <div class="nav-item" data-mega="evaluation">
        <a class="nav-trigger{cur('evaluation')}" href="index.html#evaluation"><span {t('评价体系', 'Evaluation')}</span>{caret}</a>
      </div>
      <div class="nav-item" data-mega="services">
        <a class="nav-trigger{cur('services')}" href="index.html#services"><span {t('服务', 'Services')}</span>{caret}</a>
      </div>
      <div class="nav-item" data-mega="cases">
        <a class="nav-trigger{cur('cases')}" href="index.html#cases"><span {t('客户案例', 'Customers')}</span>{caret}</a>
      </div>
      <div class="nav-item" data-mega="solutions">
        <a class="nav-trigger{cur('solutions')}" href="index.html#solutions"><span {t('方案', 'Solutions')}</span>{caret}</a>
      </div>
      <div class="nav-item" data-mega="about">
        <a class="nav-trigger{cur('about')}" href="index.html#about"><span {t('关于我们', 'Company')}</span>{caret}</a>
      </div>
    </nav>

    <div class="header-actions">
      <div class="lang-pill" role="group" aria-label="Language">
        <button type="button" data-lang="zh" class="active">中</button>
        <button type="button" data-lang="en">EN</button>
      </div>
      <a class="btn btn-dark btn-sm header-cta" href="index.html#contact" {t('联系我们', 'Contact Us')}</a>
      <button type="button" class="mobile-toggle" id="mobileToggle" aria-label="菜单" aria-expanded="false">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16" stroke-linecap="round"/></svg>
      </button>
    </div>
  </div>
</header>

<div class="mega-backdrop" id="megaBackdrop"></div>
<div class="mega-panel" id="megaPanel">
  <div class="wrap">
    <div class="mega-body mega-grid-2" data-mega="testbed">
      <div>
        <div class="mega-col-title" {t('实验空间', 'Testbed')}</div>
        <a class="mega-link" href="index.html#lab">
          <strong {t('3D 实验室导览', '3D Lab Tour')}</strong>
          <span {t('交互查看 9 大可调物理场地', 'Interactive tour across 9 terrain zones')}</span>
        </a>
        <a class="mega-link" href="testbed.html#terrains">
          <strong {t('9 大可调物理地形规格', '9 Terrain Specifications')}</strong>
          <span {t('平面、斜坡、楼梯、A/V/M、阶梯、跑台与升降台', 'Level, slope, stairs, A/V/M, stepped, treadmill & lift')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('传感底座', 'Sensing')}</div>
        <a class="mega-link" href="testbed.html#hardware">
          <strong {t('1,000 Hz 测力 &amp; 46 相机动捕', '1,000 Hz Plates &amp; 46-Camera Mocap', html=True)}</strong>
          <span {t('±0.05 mm 定位精度 · ≤ 1 ms 硬件同步', '±0.05 mm accuracy · ≤ 1 ms hardware sync')}</span>
        </a>
      </div>
      <div class="mega-feature">
        <div>
          <h4 {t('场景化物理实验底座', 'Reconfigurable Testbed')}</h4>
          <p {t('支撑高保真真值采集与同条件客观性能评测。', 'Powering ground-truth capture and repeatable benchmarking.')}</p>
        </div>
        <a class="mega-feature-cta" href="testbed.html" {t('进入独立实验底座页 →', 'Open Testbed Page →')}</a>
      </div>
    </div>

    <div class="mega-body mega-grid-3" data-mega="pipeline">
      <div>
        <div class="mega-col-title" {t('处理流程', 'Processing')}</div>
        <a class="mega-link" href="index.html#pipeline" data-jump-pipe="e2e">
          <strong {t('六阶段自动化管线', '6-Stage Pipeline')}</strong>
          <span {t('采集、对齐、清理、封装、质检到校验发布', 'Capture, align, clean, package, QA & release')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('质控与交付', 'QA &amp; Layers', html=True)}</div>
        <a class="mega-link" href="index.html#pipeline" data-jump-pipe="qa">
          <strong {t('六维物理质量体系', '6 Physics QA Pillars')}</strong>
          <span {t('时空对齐、运动学、六维力、动力学与 SMPL 核验', 'Timing, kinematics, 6D contact & SMPL QA')}</span>
        </a>
        <a class="mega-link" href="index.html#pipeline" data-jump-pipe="layers">
          <strong {t('五层标准数据交付', '5 Standardized Layers')}</strong>
          <span {t('骨架、六维力、SMPL、语义视频与质检报告', 'Skeleton, 6D GRF, SMPL, video & QA report')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('实时回放', 'Live Replay')}</div>
        <a class="mega-link" href="index.html#live-replay">
          <strong {t('RUN-123 同步数据回放', 'RUN-123 Sync Replay')}</strong>
          <span {t('27 关节骨架、SMPL 点云、50 标点与足底力', 'Skeleton, SMPL points, 50 markers & GRF')}</span>
        </a>
      </div>
      <div class="mega-feature">
        <div>
          <h4 {t('高质量真值数据管线', 'High-Quality Pipeline')}</h4>
          <p {t('L1–L4 全链路核验，直接投入策略训练。', 'L1–L4 verified streams ready for policy training.')}</p>
        </div>
        <a class="mega-feature-cta" href="pipeline.html" {t('查看管线规范全文 →', 'Explore Full Pipeline →')}</a>
      </div>
    </div>

    <div class="mega-body mega-grid-3" data-mega="evaluation">
      <div>
        <div class="mega-col-title" {t('核心评价维度', 'Domains')}</div>
        <a class="mega-link" href="index.html#evaluation" data-jump-eval="gait">
          <strong {t('步态 · 续航 · 能耗', 'Gait · Endurance · Energy')}</strong>
          <span {t('定位首页工作台查看关键指标与占比', 'Interactive benchmark overview')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('极限与可靠性', 'Reliability')}</div>
        <a class="mega-link" href="index.html#evaluation" data-jump-eval="disturbance">
          <strong {t('耐久 · 负载 · 抗干扰', 'Durability · Payload · Disturbance')}</strong>
          <span {t('定位首页工作台查看动态恢复测试指标', 'Perturbation recovery & payload metrics')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('行业规范与大表', 'Standards')}</div>
        <a class="mega-link" href="evaluation.html">
          <strong {t('141 项 NMIT 指标全表', '141 NMIT Full Spec')}</strong>
          <span {t('GB/T · ISO · ASTM 与 12 套分析模板详情', 'National standards & 12 analysis templates')}</span>
        </a>
      </div>
      <div class="mega-feature">
        <div>
          <h4 {t('系统性定量评价体系', 'Evaluation Framework')}</h4>
          <p {t('用统一物理指标客观衡量每次算法与整机迭代。', 'Quantifying every locomotion and control iteration.')}</p>
        </div>
        <a class="mega-feature-cta" href="evaluation.html" {t('查看完整指标明细 →', 'Full Metric System →')}</a>
      </div>
    </div>

    <div class="mega-body mega-grid-2" data-mega="services">
      <div>
        <div class="mega-col-title" {t('数据服务', 'Data Services')}</div>
        <a class="mega-link" href="index.html#data-service">
          <strong {t('物理真值数据服务', 'Ground-Truth Data')}</strong>
          <span {t('标准数据库授权与按工况定制多模态采集', 'Licensed datasets & custom scenario capture')}</span>
        </a>
        <a class="mega-link" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener">
          <strong {t('KINEFORCE 数据库 ↗', 'KINEFORCE Database ↗')}</strong>
          <span {t('kineforce.bsr-robotics.com 运控真值库', 'Frame-locked locomotion truth repository')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('评测服务', 'Evaluation Services')}</div>
        <a class="mega-link" href="index.html#eval-service">
          <strong {t('场景化场地第三方评测', 'On-Site Robot Evaluation')}</strong>
          <span {t('覆盖 6 大能力维度的客观实测与定量报告', 'Objective on-site testing across 6 NMIT domains')}</span>
        </a>
      </div>
      <div class="mega-feature">
        <div>
          <h4 {t('KINEFORCE 物理真值库', 'KINEFORCE Database')}</h4>
          <p {t('50 点动捕、40 块测力阵与 SMPL 严格对齐。', '50-marker mocap, 40 plates & SMPL frame-locked.')}</p>
        </div>
        <a class="mega-feature-cta" href="services.html" {t('查看服务详情页 →', 'Open Services Page →')}</a>
      </div>
    </div>

    <div class="mega-body mega-grid-3" data-mega="cases">
      <div>
        <div class="mega-col-title" {t('国家级机构', 'Institute')}</div>
        <a class="mega-link" href="index.html#cases" data-jump-case="caict">
          <strong {t('中国信通院（CAICT）', 'CAICT')}</strong>
          <span {t('NMDS 具身操作数据工位', 'NMDS Manipulation Data Station')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('第三方检测', 'Testing Lab')}</div>
        <a class="mega-link" href="index.html#cases" data-jump-case="cvc">
          <strong {t('广州威凯（CVC）', 'CVC Testing')}</strong>
          <span {t('LRTS 腿式机器人性能检测系统', 'LRTS Legged Robot Testing System')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('传感协同', 'Ecosystem')}</div>
        <a class="mega-link" href="index.html#cases" data-jump-case="nbit">
          <strong {t('神源生（NBIT）', 'Shenyuansheng (NBIT)')}</strong>
          <span {t('高精度六维力传感与反力验证协同', 'High-precision 6D force sensing validation')}</span>
        </a>
      </div>
      <div class="mega-feature">
        <div>
          <h4 {t('行业一线工程实证', 'Proven Customer Outcomes')}</h4>
          <p {t('来自检测认证机构与核心伙伴的实际落地部署。', 'Deployed across leading certification and research partners.')}</p>
        </div>
        <a class="mega-feature-cta" href="cases.html" {t('查看案例全文 →', 'All Case Studies →')}</a>
      </div>
    </div>

    <div class="mega-body mega-grid-2" data-mega="solutions">
      <div>
        <div class="mega-col-title" {t('系统方案', 'Systems')}</div>
        <a class="mega-link" href="index.html#solutions">
          <strong {t('LRTS &amp; NMDS 产品陈列', 'LRTS &amp; NMDS Overview', html=True)}</strong>
          <span {t('定位首页双系统核心配置与关键指标对比', 'Jump to turnkey systems on homepage')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('规格与交付', 'Specs &amp; Delivery', html=True)}</div>
        <a class="mega-link" href="solutions.html#specs">
          <strong {t('核心硬件规格表', 'Hardware Specifications')}</strong>
          <span {t('LRTS 测力/动捕与 NMDS 六维力/状态全参数', 'Full LRTS & NMDS technical tables')}</span>
        </a>
        <a class="mega-link" href="solutions.html#deployment">
          <strong {t('交付形式', 'Delivery Modes')}</strong>
          <span {t('面向数据工厂、整机厂、检测中心与高校院所', 'For data factories, OEMs, certification labs & universities')}</span>
        </a>
      </div>
      <div class="mega-feature">
        <div>
          <h4 {t('LRTS + NMDS 一体化交付', 'Turnkey Hardware &amp; Software', html=True)}</h4>
          <p {t('从场地规划、联合标定到分析软件交钥匙部署。', 'From site layout and calibration to software deployment.')}</p>
        </div>
        <a class="mega-feature-cta" href="solutions.html" {t('查看完整规格页 →', 'Open Solutions Page →')}</a>
      </div>
    </div>

    <div class="mega-body mega-grid-2" data-mega="about">
      <div>
        <div class="mega-col-title" {t('公司概况', 'Company')}</div>
        <a class="mega-link" href="index.html#about">
          <strong {t('南京佰赛睿智能科技有限公司', 'Nanjing BSR Intelligence')}</strong>
          <span {t('国际仿生科学院院士领衔，深耕运动力学二十余年', 'Led by an International Academy of Bionics Academician')}</span>
        </a>
        <a class="mega-link" href="about.html">
          <strong {t('团队与技术积淀全文', 'Company &amp; Heritage', html=True)}</strong>
          <span {t('运动力学、反力检测、全栈软硬件与行业标准', 'Biomechanics, force sensing & full-stack delivery')}</span>
        </a>
      </div>
      <div>
        <div class="mega-col-title" {t('联系我们', 'Connect')}</div>
        <a class="mega-link" href="index.html#contact">
          <strong {t('在线需求提交', 'Online Inquiry')}</strong>
          <span {t('直达 contact@bsr-robotics.com', 'Direct to contact@bsr-robotics.com')}</span>
        </a>
        <a class="mega-link" href="tel:+8617384407292">
          <strong>+86 17384407292</strong>
          <span {t('南京市建邺区贤坤路江岛智立方 E 座 1 楼', 'Bldg E 1F, Jiangdao Zhili Fang, Jianye, Nanjing')}</span>
        </a>
      </div>
      <div class="mega-feature">
        <div>
          <h4 {t('关于佰赛睿', 'About BSR Intelligence')}</h4>
          <p {t('提供可复算的物理世界真值数据与客观评测平台。', 'Physically faithful data and evaluation platforms.')}</p>
        </div>
        <a class="mega-feature-cta" href="about.html" {t('了解我们 →', 'About BSR →')}</a>
      </div>
    </div>
  </div>
</div>

<div class="mobile-drawer" id="mobileDrawer">
  <div class="mob-group">
    <div class="mob-group-title" {t('首页板块直达', 'SECTIONS')}</div>
    <div class="mob-links">
      <a href="index.html#lab" {t('实验底座', 'Testbed')}</a>
      <a href="index.html#pipeline" {t('数据管线', 'Data Pipeline')}</a>
      <a href="index.html#evaluation" {t('评价体系', 'Evaluation')}</a>
      <a href="index.html#services" {t('服务', 'Services')}</a>
      <a href="index.html#cases" {t('客户案例', 'Customers')}</a>
      <a href="index.html#solutions" {t('方案', 'Solutions')}</a>
      <a href="index.html#about" {t('关于我们', 'About Us')}</a>
      <a href="index.html#contact" {t('联系我们', 'Contact Us')}</a>
    </div>
  </div>
  <div class="mob-group">
    <div class="mob-group-title" {t('专业规格与全文', 'DEEP DIVES')}</div>
    <div class="mob-links">
      <a href="testbed.html#terrains" {t('9 大可调地形参数', '9 Terrain Specs')}</a>
      <a href="evaluation.html" {t('NMIT 141 项全量指标', '141 NMIT Metrics')}</a>
      <a href="solutions.html#specs" {t('LRTS &amp; NMDS 硬件规格表', 'LRTS &amp; NMDS Spec Table', html=True)}</a>
      <a href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener" {t('KINEFORCE 数据库 ↗', 'KINEFORCE Database ↗')}</a>
    </div>
  </div>
</div>
"""


def render_inline_contact() -> str:
    return f"""
<section class="contact-section" id="contact">
  <div class="wrap contact-grid">
    <div>
      <h2 {t('开启合作交流', 'Work With Us')}</h2>
      <p class="lead" style="margin-top:14px" {t('填写研发或检测需求，留言直达工程团队邮箱。', 'Share your project goals directly with BSR engineering.')}</p>

      <div class="contact-info-list">
        <div class="contact-line">
          <div>
            <span {t('联系电话', 'Phone')}</span><br>
            <strong>+86 17384407292</strong>
          </div>
          <button type="button" class="contact-copy-btn" data-copy="+86 17384407292" {t('复制', 'Copy')}</button>
        </div>
        <div class="contact-line">
          <div>
            <span {t('合作邮箱', 'Email')}</span><br>
            <strong>contact@bsr-robotics.com</strong>
          </div>
          <button type="button" class="contact-copy-btn" data-copy="contact@bsr-robotics.com" {t('复制', 'Copy')}</button>
        </div>
      </div>

      <p class="contact-addr" {t('南京市建邺区贤坤路江岛智立方 E 座 1 楼', 'Bldg E 1F, Jiangdao Zhili Fang, Jianye, Nanjing')}</p>
    </div>

    <form class="inline-form" id="inquiryForm">
      <div class="field">
        <label for="fName"><span {t('姓名 / 职位', 'Name / Role')}</span> <em>*</em></label>
        <input id="fName" name="name" type="text" required placeholder="例如：张工 — 运控算法负责人" data-ph-zh="例如：张工 — 运控算法负责人" data-ph-en="Alex Zhang — Locomotion Lead">
      </div>
      <div class="field">
        <label for="fEmail"><span {t('工作邮箱', 'Work Email')}</span> <em>*</em></label>
        <input id="fEmail" name="email" type="email" required placeholder="name@company.com" data-ph-zh="name@company.com" data-ph-en="name@company.com">
      </div>
      <div class="field">
        <label for="fOrg"><span {t('机构 / 企业名称', 'Organization')}</span> <em>*</em></label>
        <input id="fOrg" name="org" type="text" required placeholder="单位全称" data-ph-zh="单位全称" data-ph-en="Company or institute name">
      </div>
      <div class="field">
        <label for="fPhone"><span {t('电话 / 微信（选填）', 'Phone / WeChat (Optional)')}</span></label>
        <input id="fPhone" name="phone" type="text" placeholder="便于快速沟通" data-ph-zh="便于快速沟通" data-ph-en="Optional follow-up contact">
      </div>
      <div class="field field-full">
        <label for="fScope"><span {t('合作方向', 'Interest')}</span> <em>*</em></label>
        <select id="fScope" name="scope" required>
          <option value="KINEFORCE 数据服务与定制采集" {t('KINEFORCE 数据服务与定制采集', 'KINEFORCE Data Service & Custom Capture')}</option>
          <option value="第三方场景化评测服务" {t('场景化场地第三方评测服务', 'On-Site Third-Party Evaluation Service')}</option>
          <option value="LRTS 腿式机器人性能检测系统" {t('LRTS 腿式机器人性能检测系统', 'LRTS Legged Robot Testing System')}</option>
          <option value="NMDS 具身操作数据工位" {t('NMDS 具身操作数据工位', 'NMDS Manipulation Data Station')}</option>
        </select>
      </div>
      <div class="field field-full">
        <label for="fNotes"><span {t('需求简述（选填）', 'Notes (Optional)')}</span></label>
        <textarea id="fNotes" name="notes" placeholder="待测机型、目标工况或交付需求..." data-ph-zh="待测机型、目标工况或交付需求..." data-ph-en="Robot platform, test scenarios, or delivery scope..."></textarea>
      </div>
      <div class="form-foot">
        <span class="form-note" {t('直发至 contact@bsr-robotics.com', 'Sent directly to contact@bsr-robotics.com')}</span>
        <button type="submit" class="btn btn-dark" id="submitInquiryBtn" {t('立即发送', 'Send Inquiry')}</button>
      </div>
    </form>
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
        <div class="footer-co" {t('南京佰赛睿智能科技有限公司', 'Nanjing BSR Intelligence Technology Co., Ltd.')}</div>
        <p class="footer-mission" {t('专注于物理世界真值数据供给与机器人性能评测。', 'Physics-grounded multimodal data and objective robot benchmarking.')}</p>
      </div>

      <div>
        <div class="footer-col-title" {t('平台与体系', 'Platform')}</div>
        <ul class="footer-links">
          <li><a href="index.html#lab" {t('实验底座', 'Testbed')}</a></li>
          <li><a href="index.html#pipeline" {t('高质量数据管线', 'Data Pipeline')}</a></li>
          <li><a href="index.html#evaluation" {t('系统性评价体系', 'Evaluation')}</a></li>
        </ul>
      </div>

      <div>
        <div class="footer-col-title" {t('服务与方案', 'Services &amp; Solutions', html=True)}</div>
        <ul class="footer-links">
          <li><a href="index.html#data-service" {t('数据服务', 'Data Services')}</a></li>
          <li><a href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener" {t('KINEFORCE ↗', 'KINEFORCE ↗')}</a></li>
          <li><a href="index.html#eval-service" {t('评测服务', 'Evaluation Services')}</a></li>
          <li><a href="index.html#solutions" {t('LRTS &amp; NMDS 方案', 'LRTS &amp; NMDS Solutions', html=True)}</a></li>
        </ul>
      </div>

      <div>
        <div class="footer-col-title" {t('联系我们', 'Contact')}</div>
        <ul class="footer-links">
          <li><a href="index.html#cases" {t('客户案例', 'Customer Stories')}</a></li>
          <li><a href="index.html#about" {t('关于佰赛睿', 'About BSR')}</a></li>
          <li><a href="mailto:contact@bsr-robotics.com">contact@bsr-robotics.com</a></li>
          <li><a href="tel:+8617384407292">+86 17384407292</a></li>
          <li><span {t('南京市建邺区贤坤路江岛智立方 E 座 1 楼', 'Bldg E 1F, Jiangdao Zhili Fang, Jianye, Nanjing')}</span></li>
        </ul>
      </div>
    </div>

    <div class="footer-bottom">
      <span {t('© 2026 南京佰赛睿智能科技有限公司 · 保留所有权利', '© 2026 Nanjing BSR Intelligence Technology Co., Ltd. All rights reserved.')}</span>
    </div>
  </div>
</footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
"""


def render_page(filename: str, active_key: str, title_zh: str, title_en: str, main_html: str, include_lab3d: bool = False, use_fullbleed_hero: bool = False) -> None:
    hero_css = f'<link rel="stylesheet" href="{asset_url("assets/hero3d.css")}">' if use_fullbleed_hero else ""
    body_cls = ' class="overview rest"' if use_fullbleed_hero else ""
    if use_fullbleed_hero:
        lab_script = f'<script src="{asset_url("assets/hero3d.js")}" defer></script>'
    elif include_lab3d:
        lab_script = f'<script src="{asset_url("assets/lab3d.js")}" defer></script>'
    else:
        lab_script = ""
    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <meta name="description" content="南京佰赛睿智能科技有限公司 — 物理 AI 真值数据与性能评测平台，提供场景化实验底座、高质量数据管线、NMIT 评价体系、KINEFORCE 数据库、LRTS 与 NMDS 系统方案。">
  <link rel="icon" type="image/png" href="assets/bsr-favicon.png">
  <title>{title_zh}</title>
  <link rel="stylesheet" href="{asset_url("assets/site.css")}">
  {hero_css}
</head>
<body{body_cls} data-title-zh="{title_zh}" data-title-en="{title_en}">
{render_header(active_key)}
<main>
{main_html}
</main>
{render_footer()}
<script src="{asset_url("assets/site.js")}" defer></script>
{lab_script}
</body>
</html>
"""
    (OUT_DIR / filename).write_text(doc, encoding="utf-8")
    print(f"Generated {filename} ({len(doc):,} chars)")


def fullbleed_hero_html() -> str:
    return f"""
  <section id="lab" aria-label="物理 AI 真值数据与性能评测平台三维全览">
    <div id="heroSplash" aria-hidden="true">
      <div class="splash-aura"></div>
      <div class="splash-core">
        <img class="splash-logo" src="assets/logo.svg" alt="" width="150" height="36">
        <div class="splash-line"><span></span></div>
        <p class="splash-note" {t('正在进入三维实验空间', 'Entering 3D Lab')}</p>
      </div>
    </div>
    <div id="stage" role="img" aria-label="场景化实验环境三维全览。可拖动旋转、缩放视角，点击热点或下方场景坞切换测试场地。"></div>
    <div id="poster">
      <img id="room" alt="场景化实验环境三维全览" fetchpriority="high" src="assets/room.webp">
    </div>
    <div id="shade" aria-hidden="true"></div>

    <section id="intro">
      <h1 {t('物理 AI <span class="accent">真值数据</span>', 'Physical AI <span class="accent">Ground Truth</span>', html=True)}</h1>
      <p class="hero-subtitle" {t('与性能评测平台', '&amp; Performance Evaluation', html=True)}</p>
      <p class="sub" {t('场景化真值采集、全链路质检与客观性能评测。', 'Physics-grounded capture, full-stack QA, and objective benchmarking.')}</p>
      <div class="actions">
        <button class="primary" id="tour" type="button">
          <i data-icon="play"></i>
          <span {t('沉浸式导览', 'Guided Tour')}</span>
        </button>
        <a class="action-pill" href="#live-replay">
          <span {t('探索数据回放', 'Explore Replay')}</span>
          <i data-icon="down"></i>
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
        <span {t('结束导览', 'End Tour')}</span>
      </button>
      <span class="tour-progress-track" aria-hidden="true"><b id="tourProgressBar"></b></span>
    </div>

    <div id="anchors" role="group" aria-label="三维测试场地热点"></div>

    <aside id="details" aria-live="polite">
      <div class="detail-top">
        <button class="back" data-to="1" type="button">
          <i data-icon="back"></i>
          <span {t('返回全览', 'All Zones')}</span>
        </button>
        <div class="detail-nav">
          <button id="prevScene" type="button" title="上一场地 (←)" aria-label="上一场地"><i data-icon="chevL"></i></button>
          <button id="nextScene" type="button" title="下一场地 (→)" aria-label="下一场地"><i data-icon="chevR"></i></button>
        </div>
      </div>
      <h2 id="detailTitle">平面场地</h2>
      <div class="detail-media" id="detailMedia">
        <img id="detailImg" src="assets/zones/level.webp" alt="平面场地实景图">
      </div>
      <p id="detailDesc"></p>
      <div class="spec-card">
        <div id="tech"></div>
      </div>
      <div class="detail-footer">
        <a class="action" id="detailCta" href="#live-replay">
          <span id="detailCtaText" {t('查看动捕与测力回放', 'Explore Mocap & 6D Force Replay')}</span>
          <i data-icon="arrow"></i>
        </a>
      </div>
    </aside>

    <div class="stage-controls">
      <div id="guide" aria-hidden="true">
        <svg viewBox="0 0 32 24" fill="none" stroke="currentColor" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round">
          <path d="M8 7C3 8 1 10 1 12s5 5 15 5 15-3 15-5-3-4-7-5M13 13l4 4-4 4M16 3v7"/>
        </svg>
        <span {t('拖动环视', 'Drag to Orbit')}</span>
        <em>·</em>
        <span {t('点击进入场地', 'Click Zone')}</span>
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

    <span id="fallback" role="status" hidden {t('静态全览模式', 'Static Preview Mode')}</span>
  </section>
    """


def replay_widget_html() -> str:
    return f"""
    <div class="replay-wrap" id="live-replay">
      <div class="replay-bar">
        <div class="replay-bar-title">
          <span class="eyebrow-dot"></span>
          <span {t('RUN-123 同步数据回放', 'RUN-123 Live Sync Replay')}</span>
        </div>
        <a class="text-link" style="font-size:13.5px" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener" {t('前往 KINEFORCE ↗', 'Open KINEFORCE ↗')}</a>
      </div>
      <iframe id="motion" class="replay-iframe" src="replay.html" title="KINEFORCE 动捕骨架、SMPL 网格点与六维力同步回放"></iframe>
    </div>
    """


def pipeline_section_html() -> str:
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
    <section class="section section-subtle" id="pipeline">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('高质量数据管线', 'High-Quality Data Pipeline')}</h2>
            <p {t('端到端自动化处理、六维物理质检与五层标准资产输出。', 'Automated 6-stage processing, physics QA, and 5-layer standardized delivery.')}</p>
          </div>
          <a class="text-link" href="pipeline.html" {t('查看详情 →', 'Pipeline Details →')}</a>
        </div>

        <div class="pipe-strip" id="e2e">
          <h3 {t('端到端处理链路', 'End-to-End Pipeline')}</h3>
          <div class="pipe-flow">
            {step_cards}
          </div>
        </div>

        <div class="editorial-split-2">
          <article id="qa">
            <h3 {t('六维物理质量体系', 'Six-Dimension Physics QA')}</h3>
            <ul class="bullet-list">
              <li {t('毫秒级跨模态硬件时空对齐', 'Sub-ms cross-modal hardware sync')}</li>
              <li {t('标记点保真与四元数平滑核验', 'Kinematic fidelity & dropout checks')}</li>
              <li {t('左右足接触相位与跨板六维力验证', '6D contact phase & straddle validation')}</li>
              <li {t('足底滑移与全身动力学闭合校验', 'Foot slip & inverse dynamics closure')}</li>
              <li {t('50 点实测至 SMPL 拟合精度核验', '50-marker to SMPL MPMPE fit QA')}</li>
              <li {t('Parquet / NPZ / LeRobot V3 一致性检验', 'Parquet / NPZ / LeRobot V3 schema check')}</li>
            </ul>
          </article>

          <article id="layers">
            <h3 {t('五层标准数据交付', 'Five Standardized Data Layers')}</h3>
            <ul class="bullet-list">
              <li {t('运动学骨架：全身位姿、速度与关节状态', 'Kinematic Skeleton: whole-body pose & joint states')}</li>
              <li {t('地面六维力：40 块测力板 1,000 Hz 力与 CoP', '6D Ground Force: 1,000 Hz wrenches & CoP')}</li>
              <li {t('SMPL / AMASS：参数化体型与网格表达', 'SMPL / AMASS: parametric body mesh alignment')}</li>
              <li {t('任务语义与视频：动作分段与头部脱敏视频', 'Semantics & Video: action labels & head-blurred RGB')}</li>
              <li {t('质量报告：L1–L4 质控等级与误差统计', 'Quality Report: L1–L4 QA grades & error logs')}</li>
            </ul>
          </article>
        </div>

        {replay_widget_html()}
      </div>
    </section>
    """


def evaluation_section_html() -> str:
    return f"""
    <section class="section" id="evaluation">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('系统性评价体系', 'Systematic Evaluation Framework')}</h2>
            <p {t('对齐国内外行业规范，沉淀 141 项 NMIT 性能指标与 12 套分析模板。', 'Standards-aligned evaluation with 141 NMIT metrics and 12 analysis templates.')}</p>
          </div>
          <a class="text-link" href="evaluation.html" {t('查看全部指标 →', 'Full Metric System →')}</a>
        </div>

        <div class="editorial-cols-3">
          <div class="editorial-col" id="standards">
            <h3 {t('行业标准对齐', 'Industry Standards')}</h3>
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
            <h3 {t('NMIT 指标与分析模板', 'NMIT Metrics &amp; Templates', html=True)}</h3>
            <p {t('包含具身 77 条 + 人体 64 条定量指标，配套 SI 对称性、PCI 相位、CoT 运输代价等 12 套通用分析模板。', '141 metrics (77 embodied + 64 human) with 12 reusable mathematical analysis templates (SI, PCI, CoT).')}</p>
          </div>

          <div class="editorial-col" id="leaderboard">
            <h3 {t('行业打榜与机器人检测', 'Leaderboards &amp; Testing', html=True)}</h3>
            <p {t('在同一物理工况下开展跨机型横向打榜与跨版本回归测评，客观呈现迭代增益。', 'Apples-to-apples cross-robot leaderboards and version regression under identical physical conditions.')}</p>
          </div>
        </div>

        <div class="module-gap">
          <table class="spec-table">
            <thead>
              <tr>
                <th {t('NMIT 具身评价维度（77 条）', 'NMIT Embodied Dimension (77 Metrics)')}</th>
                <th class="col-num" {t('指标数', 'Count')}</th>
                <th {t('核心指标与模板', 'Key Metrics &amp; Templates', html=True)}</th>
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
                <td {t('三、能耗', '3. Energy Efficiency')}</td>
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


def services_section_html() -> str:
    return f"""
    <section class="section" id="services">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('服务', 'Services')}</h2>
            <p {t('面向物理 AI 研发与验证，提供高质量数据服务与场景化场地评测服务。', 'Ground-truth data services and on-site third-party robot evaluation.')}</p>
          </div>
          <a class="text-link" href="services.html" {t('查看服务详情 →', 'Service Details →')}</a>
        </div>

        <div class="grid-2">
          <article class="card" id="data-service">
            <div>
              <h3 {t('数据服务', 'Data Services')}</h3>
              <p {t('提供 50 点动捕、40 块测力阵、AMASS/SMPL 姿态与脱敏视频真值数据，支持数据库授权与按工况定制采集。', 'Frame-locked 50-marker mocap, 40-plate 6D forces, SMPL kinematics & head-blurred RGB via licensing or custom capture.')}</p>
              <div class="service-callout">
                <div class="service-callout-head">
                  <strong>KINEFORCE</strong>
                  <a class="text-link" style="font-size:13.5px" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener">kineforce.bsr-robotics.com ↗</a>
                </div>
                <p {t('物理真值多模态运控数据库，涵盖走跑、转向与多地形过渡序列，全链路 L1–L4 质控锁帧。', 'Physics-grounded locomotion database with walking, running, turning & terrain transitions in strict L1–L4 lock.')}</p>
              </div>
            </div>
            <div style="display:flex;gap:12px;flex-wrap:wrap">
              <a class="btn btn-blue btn-sm" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener" {t('访问 KINEFORCE ↗', 'Open KINEFORCE ↗')}</a>
              <a class="btn btn-ghost btn-sm" href="#contact" {t('定制采集', 'Custom Capture')}</a>
            </div>
          </article>

          <article class="card" id="eval-service">
            <div>
              <h3 {t('评测服务', 'Evaluation Services')}</h3>
              <p {t('依托自建 9 大可调物理实验场地，面向整机厂商与研发团队提供客观、可复现的第三方委托评测服务。', 'Objective, repeatable third-party evaluation across BSR\'s 9-zone reconfigurable physical testbed.')}</p>
              <ul class="bullet-list">
                <li {t('9 大可调物理场地进场实测，覆盖平地、斜坡、楼梯与扰动工况', '9 reconfigurable test zones spanning level, slope, stairs & perturbation')}</li>
                <li {t('输出 141 项 NMIT 定量指标报告，原始遥测与同步视频全量可追溯', '141 NMIT quantitative metrics with traceable telemetry & synchronized video')}</li>
                <li {t('支撑跨版本算法回归对比与跨机型横向打榜验证', 'Supports cross-version policy regression & cross-robot benchmarking')}</li>
              </ul>
            </div>
            <div>
              <a class="btn btn-dark btn-sm" href="#contact" {t('预约场地评测', 'Book Evaluation')}</a>
            </div>
          </article>
        </div>
      </div>
    </section>
    """


def cases_section_html(compact: bool = False) -> str:
    return f"""
    <section class="section" id="cases">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('客户案例', 'Customer Case Studies')}</h2>
            <p {t('携手中国信通院、广州威凯及神源生，推动操作工位、腿式检测系统与高精度力传感在行业一线落地。', 'Deploying NMDS stations, LRTS testing systems, and 6D force validation with leading institutions.')}</p>
          </div>
          {'<a class="text-link" href="cases.html" ' + t('查看完整案例 →', 'Full Case Studies →') + '</a>' if compact else ''}
        </div>

        <div class="case-hero-block" id="caict">
          <h3 class="card-title-lg" {t('中国信通院：NMDS 具身操作数据工位', 'CAICT: NMDS Manipulation Data Station')}</h3>
          <p {t('以力为测量底座，采集即标注。随板预装 1,000 Hz 六维力与 100 Hz 状态传感，实时规则质检并原生导出 LeRobot V3。', 'Force-grounded manipulation station with 1,000 Hz 6D force & 100 Hz state sensing, real-time QA, and LeRobot V3 export.')}</p>
          <div class="nmds-trio" style="margin-top:24px">
            <div class="nmds-item">
              <div class="nmds-thumb"><img src="assets/nmds/nmds_3.png" alt="NMDS 01 类型板"></div>
              <strong {t('01 · 类型板', '01 · Type Board')}</strong>
              <span {t('按钮、旋钮、插拔接口与墙面开关插座', 'Buttons, knobs, ports & wall switches')}</span>
            </div>
            <div class="nmds-item">
              <div class="nmds-thumb"><img src="assets/nmds/nmds_2.png" alt="NMDS 02 场景板"></div>
              <strong {t('02 · 场景板', '02 · Scenario Board')}</strong>
              <span {t('电力巡检急停、刀开关、空开与防水插座', 'Power inspection e-stop, switches & breaker')}</span>
            </div>
            <div class="nmds-item">
              <div class="nmds-thumb"><img src="assets/nmds/nmds_1.png" alt="NMDS 03 原位载体"></div>
              <strong {t('03 · 原位载体', '03 · In-Situ Rigs')}</strong>
              <span {t('抽屉组、柜组与门组原位装配载体', 'Realistic in-situ drawer, cabinet & door rigs')}</span>
            </div>
          </div>
          <div class="nmds-ui-frame">
            <img src="assets/nmds/nmds_0.png" alt="NMDS 采集与回放软件界面">
          </div>
        </div>

        <div class="grid-2 module-gap">
          <article class="card" id="cvc">
            <div>
              <h3 {t('广州威凯：腿式机器人性能检测系统（LRTS）', 'CVC Testing: Legged Robot Testing System (LRTS)')}</h3>
              <p {t('交付软硬件一体化 LRTS 系统，集成可调地形、高频测力阵列、光学动捕与 NMIT 评测软件，支撑第三方权威认证检测。', 'Turnkey LRTS integrating adjustable terrains, 6D force plates, optical mocap, and NMIT certification software.')}</p>
              <div class="case-card-media">
                <img src="assets/lrts_3.png" alt="广州威凯交付：LRTS 腿式机器人性能检测系统软件界面">
              </div>
            </div>
          </article>

          <article class="card" id="nbit">
            <div>
              <h3 {t('神源生（NBIT）：高精度六维力传感协同', 'Shenyuansheng (NBIT): 6D Force Sensing Synergy')}</h3>
              <p {t('协同打通高精度六维力传感与地面及操作反力真值验证链路，共同夯实底层力觉感知精度。', 'Deep collaboration connecting precision 6-axis force sensors with ground and manipulation truth validation.')}</p>
              <div class="case-card-media">
                <img src="assets/shot_2.webp" alt="神源生 NBIT 六维力传感与多模态反力检测协同">
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>
    """


def solutions_section_html() -> str:
    return f"""
    <section class="section section-subtle" id="solutions">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('系统方案与硬件规格', 'Solutions &amp; Hardware Specifications', html=True)}</h2>
            <p {t('面向检测机构、数据工厂、整机厂与高校院所的交钥匙交付方案。', 'Turnkey systems for certification labs, data factories, OEMs & universities.')}</p>
          </div>
          <a class="text-link" href="solutions.html" {t('查看方案详情 →', 'Full Solutions →')}</a>
        </div>

        <div class="grid-2" id="products">
          <div class="card">
            <div>
              <h3 {t('腿式机器人性能检测系统（LRTS）', 'Legged Robot Testing System (LRTS)')}</h3>
              <p {t('集成可调物理地形、六维测力阵列、光学动捕与 NMIT 自动化评价软件。', 'Adjustable terrains, 6D force plates, optical mocap & automated NMIT software.')}</p>
            </div>
          </div>
          <div class="card">
            <div>
              <h3 {t('灵巧操作力交互数采与评测系统（NMDS）', 'Dexterous Manipulation System (NMDS)')}</h3>
              <p {t('集成对象侧六维力与状态传感、规则引擎打标与 LeRobot V3 原生导出。', 'Object-side 6D force & state sensors with real-time QA labeling and LeRobot V3 export.')}</p>
            </div>
          </div>
        </div>

        <div id="specs" class="module-gap">
          <table class="spec-table">
            <thead>
              <tr>
                <th {t('子系统', 'Subsystem')}</th>
                <th {t('核心配置', 'Configuration')}</th>
                <th {t('关键指标', 'Performance')}</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td {t('LRTS · 可调地形与六维测力', 'LRTS · Terrains &amp; 6D Plates', html=True)}</td>
                <td {t('40 块平地阵 + 斜坡 (0°–30°) / 9 级楼梯 (80–200 mm) / A·V (±15°) / M·阶梯 (≥88 mm) / 跑台 / 升降台', '40-plate cross + Slope (0–30°) / 9-step Stairs (80–200 mm) / A·V (±15°) / M·Stepped (≥88 mm) / Treadmill / Lift')}</td>
                <td {t('测力 1,000 Hz · 静载 500 kg · 角度误差 ≤0.2° / 高度 ≤1 mm', '1,000 Hz · 500 kg · Angle ≤0.2° / Height ≤1 mm')}</td>
              </tr>
              <tr>
                <td {t('LRTS · 光学动捕与硬件同步', 'LRTS · Optical Mocap &amp; Sync', html=True)}</td>
                <td {t('46 台高速红外动捕相机 + 多视角 RGB + 触发器', '46 IR mocap cameras + synced RGB + trigger hub')}</td>
                <td {t('动捕 200 Hz · 精度 ±0.05 mm · 硬件同步 ≤1 ms', '200 Hz · ±0.05 mm · Sync ≤1 ms')}</td>
              </tr>
              <tr>
                <td {t('NMDS · 对象侧六维力测量', 'NMDS · Object-Side 6D Force')}</td>
                <td {t('类型板 (400×400 mm) / 场景板 / 原位载体', 'Type boards / Scenario boards / In-situ rigs')}</td>
                <td {t('采样 1,000 Hz · 精度 ≤0.5% F.S. · 重复性 ≤0.1% F.S.', '1,000 Hz · ≤0.5% F.S. · Repeatability ≤0.1% F.S.')}</td>
              </tr>
              <tr>
                <td {t('NMDS · 状态传感与规则引擎', 'NMDS · State &amp; QA Engine', html=True)}</td>
                <td {t('通断 / 角度 / 位移传感 + 采集即标注软件', 'Switch / angle / displacement sensors + auto-QA')}</td>
                <td {t('状态 100 Hz · 自动打标 · 原生导出 LeRobot V3', '100 Hz · Auto-labeling · Native LeRobot V3')}</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="grid-2 module-gap" id="deployment">
          <div class="card"><div><h3 {t('数据工厂与本体研发', 'Data Factories &amp; OEMs', html=True)}</h3><p {t('按场地模块化选配，数据采集即自动标注，支持高速策略训练与跨版本回归。', 'Modular site sizing with auto-labeling at capture for rapid policy regression.')}</p></div></div>
          <div class="card"><div><h3 {t('第三方评测与高校院所', 'Certification &amp; Research')}</h3><p {t('从场地规划、结构定制到联合标定交钥匙交付，口径可复现，支撑权威认证与科研实验。', 'Turnkey site setup and calibration with reproducible benchmarks for certification and research.')}</p></div></div>
        </div>
      </div>
    </section>
    """


def home_pipeline_html() -> str:
    return f"""
    <section class="section section-subtle" id="pipeline">
      <div class="wrap">
        <div class="section-head" style="margin-bottom:36px">
          <div>
            <h2 {t('高质量数据管线', 'High-Quality Data Pipeline')}</h2>
            <p {t('端到端时空锁帧、六维物理质检与多模态真值资产标准输出。', 'End-to-end hardware sync, physics QA, and standardized multimodal delivery.')}</p>
          </div>
          <div class="pipe-kpis">
            <div class="pipe-kpi"><strong>6</strong><span {t('自动化处理阶段', 'Auto Stages')}</span></div>
            <div class="pipe-kpi"><strong>6</strong><span {t('物理质检维度', 'Physics QA Pillars')}</span></div>
            <div class="pipe-kpi"><strong>5</strong><span {t('标准资产层级', 'Data Layers')}</span></div>
          </div>
        </div>

        <div class="replay-wrap is-hero-replay" id="live-replay">
          <div class="replay-bar">
            <div class="replay-bar-title">
              <span class="eyebrow-dot"></span>
              <span {t('RUN-123 同步数据回放', 'RUN-123 Live Sync Replay')}</span>
            </div>
            <a class="text-link" style="font-size:13.5px" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener" {t('前往 KINEFORCE ↗', 'Open KINEFORCE ↗')}</a>
          </div>
          <iframe id="motion" class="replay-iframe" src="replay.html" title="KINEFORCE 动捕骨架、SMPL 网格点与六维力同步回放"></iframe>
        </div>

        <div class="pipe-dock">
          <div class="pipe-dock-bar">
            <div class="pill-tabs" role="tablist">
              <button type="button" class="pill-tab active" data-pipe-tab="e2e" {t('端到端管线', '6-Stage Flow')}</button>
              <button type="button" class="pill-tab" data-pipe-tab="qa" {t('六维物理质检', '6 Physics QA')}</button>
              <button type="button" class="pill-tab" data-pipe-tab="layers" {t('五层标准交付', '5 Data Layers')}</button>
            </div>
            <a class="text-link" href="pipeline.html" {t('查看完整管线规范 →', 'Explore Full Pipeline →')}</a>
          </div>

          <div class="pipe-pane active" data-pipe-pane="e2e">
            <div class="pipe-chip"><b>01</b><span {t('多模态硬件同步采集', 'Synchronized Capture')}</span></div>
            <div class="pipe-chip"><b>02</b><span {t('全局坐标系空间对齐', 'Spatial Frame Alignment')}</span></div>
            <div class="pipe-chip"><b>03</b><span {t('离群点与缺帧自动清理', 'Dropout & Outlier Cleaning')}</span></div>
            <div class="pipe-chip"><b>04</b><span {t('Parquet / NPZ / LeRobot 封装', 'Multi-Format Packaging')}</span></div>
            <div class="pipe-chip"><b>05</b><span {t('接触动力学物理闭合核验', 'Physics Closure Check')}</span></div>
            <div class="pipe-chip"><b>06</b><span {t('L1–L4 质控等级校验发布', 'L1–L4 Verified Release')}</span></div>
          </div>

          <div class="pipe-pane" data-pipe-pane="qa">
            <div class="pipe-chip"><b>Q1</b><span {t('毫秒级跨模态硬件时空对齐', 'Sub-ms cross-modal sync')}</span></div>
            <div class="pipe-chip"><b>Q2</b><span {t('标记点保真与四元数平滑核验', 'Kinematic fidelity QA')}</span></div>
            <div class="pipe-chip"><b>Q3</b><span {t('左右足接触相位与跨板六维力', '6D straddle contact QA')}</span></div>
            <div class="pipe-chip"><b>Q4</b><span {t('足底滑移与全身动力学闭合', 'Foot slip & ID closure')}</span></div>
            <div class="pipe-chip"><b>Q5</b><span {t('50 点实测至 SMPL 拟合精度', '50-marker SMPL fit error')}</span></div>
            <div class="pipe-chip"><b>Q6</b><span {t('Parquet / NPZ / LeRobot V3 一致性', 'LeRobot V3 schema verify')}</span></div>
          </div>

          <div class="pipe-pane" data-pipe-pane="layers">
            <div class="pipe-chip"><b>L1</b><span {t('运动学骨架：全身位姿与关节状态', 'Whole-body Skeleton & Joints')}</span></div>
            <div class="pipe-chip"><b>L2</b><span {t('地面六维力：1,000 Hz 力与 CoP', '1,000 Hz 6D GRF & CoP')}</span></div>
            <div class="pipe-chip"><b>L3</b><span {t('SMPL / AMASS：参数化体型网格', 'SMPL / AMASS Mesh Lock')}</span></div>
            <div class="pipe-chip"><b>L4</b><span {t('任务语义与头部隐私脱敏视频', 'Semantics & Head-Blurred RGB')}</span></div>
            <div class="pipe-chip"><b>L5</b><span {t('质量报告：L1–L4 分级与误差日志', 'L1–L4 Grades & Error Logs')}</span></div>
          </div>
        </div>
      </div>
    </section>
    """


def home_evaluation_html() -> str:
    return f"""
    <section class="section section-dark" id="evaluation">
      <div class="wrap">
        <div class="section-head" style="margin-bottom:44px">
          <div>
            <h2 {t('系统性评价体系', 'Systematic Evaluation Framework')}</h2>
            <p {t('兼容国标与国际规范，以 141 项定量指标客观标定每次算法迭代。', 'Standards-aligned benchmarking across 141 quantitative NMIT metrics.')}</p>
            <div style="margin-top:16px">
              <a class="text-link" href="evaluation.html" {t('查看完整指标与模板 →', 'Full Metrics & Templates →')}</a>
            </div>
          </div>
          <div class="eval-kpi-row">
            <div class="eval-kpi"><strong>141</strong><span {t('NMIT 定量指标', 'NMIT Metrics')}</span></div>
            <div class="eval-kpi"><strong>12</strong><span {t('通用分析模板', 'Analysis Templates')}</span></div>
            <div class="eval-kpi"><strong>8+</strong><span {t('兼容国内外标准', 'Global Standards')}</span></div>
          </div>
        </div>

        <div class="eval-bench">
          <div class="eval-nav" role="tablist">
            <button type="button" class="eval-tab active" data-eval-tab="gait"><span {t('一、步态表现', '1. Gait')}</span><em>46</em></button>
            <button type="button" class="eval-tab" data-eval-tab="endurance"><span {t('二、续航能力', '2. Endurance')}</span><em>9</em></button>
            <button type="button" class="eval-tab" data-eval-tab="energy"><span {t('三、能耗效率', '3. Energy')}</span><em>9</em></button>
            <button type="button" class="eval-tab" data-eval-tab="durability"><span {t('四、长时耐久', '4. Durability')}</span><em>4</em></button>
            <button type="button" class="eval-tab" data-eval-tab="payload"><span {t('五、负载稳定', '5. Payload')}</span><em>5</em></button>
            <button type="button" class="eval-tab" data-eval-tab="disturbance"><span {t('六、抗干扰恢复', '6. Disturbance')}</span><em>4</em></button>
          </div>

          <div class="eval-stage">
            <div class="eval-pane active" data-eval-pane="gait">
              <div class="eval-pane-head">
                <h3 {t('步态运动学与动力学评估', 'Gait Kinematics &amp; Kinetics', html=True)}</h3>
                <span class="eval-pane-count" {t('46 / 77 条具身指标 · 60%', '46 / 77 Embodied Metrics · 60%')}</span>
              </div>
              <div class="eval-bar-track"><div class="eval-bar-fill" style="width:60%"></div></div>
              <p class="eval-pane-desc" {t('结合高速动捕与足底六维力双峰曲线，量化双足/四足在平地、斜坡、楼梯与复杂地形下的协调性、步态对称与速度跟踪误差。', 'Quantifies coordination, stride symmetry, and velocity tracking across flat, ramp, stairs, and rough terrains.')}</p>
              <div class="eval-chip-grid">
                <div class="eval-chip" {t('步频 / 步长偏差与速度跟踪误差', 'Cadence / Stride & Velocity Error')}</div>
                <div class="eval-chip" {t('支撑冲量对称性指数 (SI)', 'Stance Impulse Symmetry (SI)')}</div>
                <div class="eval-chip" {t('步态相位协调指数 (PCI / Δφ)', 'Phase Coordination Index (Δφ)')}</div>
                <div class="eval-chip" {t('Fz 双峰冲量曲线与最大爬坡坡度', 'Fz Dual-Peak GRF & Max Slope')}</div>
              </div>
              <div class="eval-pane-std" {t('对标规范：GB/T 44251-2024 · ISO 18646-5', 'Aligned Standards: GB/T 44251-2024 · ISO 18646-5')}</div>
            </div>

            <div class="eval-pane" data-eval-pane="endurance">
              <div class="eval-pane-head">
                <h3 {t('连续续航与工况达成度评估', 'Continuous Endurance &amp; Range', html=True)}</h3>
                <span class="eval-pane-count" {t('9 / 77 条具身指标 · 12%', '9 / 77 Embodied Metrics · 12%')}</span>
              </div>
              <div class="eval-bar-track"><div class="eval-bar-fill" style="width:18%"></div></div>
              <p class="eval-pane-desc" {t('在跑台与可调坡道条件下连续实测静立待机、空载及额定负载续航里程，追踪电量下降末期的步态漂移。', 'Continuous range validation under unloaded, loaded, and sloped walking while tracking low-battery gait drift.')}</p>
              <div class="eval-chip-grid">
                <div class="eval-chip" {t('单次满电连续行走里程与时长', 'Single-Charge Range & Duration')}</div>
                <div class="eval-chip" {t('静立平衡待机保持时长', 'Static Standing Endurance')}</div>
                <div class="eval-chip" {t('标称续航里程实测达成率', 'Nominal Range Achievement Rate')}</div>
                <div class="eval-chip" {t('低电末期步态稳定性漂移量', 'Low-Battery Gait Drift')}</div>
              </div>
              <div class="eval-pane-std" {t('对标规范：CR-4-05-2026 · GB/T 48317.4-2026', 'Aligned Standards: CR-4-05-2026 · GB/T 48317.4-2026')}</div>
            </div>

            <div class="eval-pane" data-eval-pane="energy">
              <div class="eval-pane-head">
                <h3 {t('运输代价与绿色能效分级', 'Energy Cost of Transport &amp; Grading', html=True)}</h3>
                <span class="eval-pane-count" {t('9 / 77 条具身指标 · 12%', '9 / 77 Embodied Metrics · 12%')}</span>
              </div>
              <div class="eval-bar-track"><div class="eval-bar-fill" style="width:18%"></div></div>
              <p class="eval-pane-desc" {t('同步采集整机电压电流与机械做功功率，计算全速段运输代价 CoT，并按团体标准完成能效分级评定。', 'Synchronizes bus power and mechanical output to compute Cost of Transport (CoT) and efficiency grades.')}</p>
              <div class="eval-chip-grid">
                <div class="eval-chip" {t('整机与净运输代价 (Total / Net CoT)', 'Total & Net Cost of Transport')}</div>
                <div class="eval-chip" {t('T/CMIF 304 能效与绿色分级评定', 'T/CMIF 304 Energy Grading')}</div>
                <div class="eval-chip" {t('静立底耗功耗与行进瞬时峰值功率', 'Standby Baseline & Peak Power')}</div>
                <div class="eval-chip" {t('机械功与电功率转换综合效率', 'Electro-Mechanical Efficiency')}</div>
              </div>
              <div class="eval-pane-std" {t('对标规范：T/CMIF 304 · ASTM WK86916', 'Aligned Standards: T/CMIF 304 · ASTM WK86916')}</div>
            </div>

            <div class="eval-pane" data-eval-pane="durability">
              <div class="eval-pane-head">
                <h3 {t('长时连续运行可靠性与热漂移', 'Long-Horizon Reliability &amp; Thermal Drift', html=True)}</h3>
                <span class="eval-pane-count" {t('4 / 77 条具身指标 · 5%', '4 / 77 Embodied Metrics · 5%')}</span>
              </div>
              <div class="eval-bar-track"><div class="eval-bar-fill" style="width:10%"></div></div>
              <p class="eval-pane-desc" {t('面向整机量产可靠性验证，统计长周期跑台测试下的首次无故障里程、百小时停机频次与关节温升导致的步态退化。', 'Production reliability testing measuring MTBF run length, stops per 100h, and thermal gait degradation.')}</p>
              <div class="eval-chip-grid">
                <div class="eval-chip" {t('首次非计划停机连续行走里程', 'First-Stop Continuous Mileage')}</div>
                <div class="eval-chip" {t('百小时平均故障 / 失稳停机率', 'Fault Stops per 100 Hours')}</div>
                <div class="eval-chip" {t('试验前后运动学基准对比偏差', 'Pre / Post Baseline Deviation')}</div>
                <div class="eval-chip" {t('关节温升过程步态动态漂移', 'Thermal Operating Gait Drift')}</div>
              </div>
              <div class="eval-pane-std" {t('对标规范：GB/T 38124-2019 · ISO/TS 25213', 'Aligned Standards: GB/T 38124-2019 · ISO/TS 25213')}</div>
            </div>

            <div class="eval-pane" data-eval-pane="payload">
              <div class="eval-pane-head">
                <h3 {t('对称与偏置负载运动稳定性', 'Symmetric &amp; Offset Payload Stability', html=True)}</h3>
                <span class="eval-pane-count" {t('5 / 77 条具身指标 · 6%', '5 / 77 Embodied Metrics · 6%')}</span>
              </div>
              <div class="eval-bar-track"><div class="eval-bar-fill" style="width:12%"></div></div>
              <p class="eval-pane-desc" {t('考核整机在肩背/胸前对称配重与单侧偏心载荷条件下的最大通过坡度、横向偏移量及支撑反力重分配特性。', 'Validates loaded slope capability, lateral path drift, and 6D force redistribution under offset loads.')}</p>
              <div class="eval-chip-grid">
                <div class="eval-chip" {t('平地稳定行进最大对称负载', 'Max Flat Symmetric Payload')}</div>
                <div class="eval-chip" {t('额定负载下最大稳定爬坡角度', 'Loaded Max Stable Slope')}</div>
                <div class="eval-chip" {t('单侧偏置载荷极限耐受质量', 'Max Offset Load Tolerance')}</div>
                <div class="eval-chip" {t('偏心载荷引起的横向航向漂移', 'Offset-Induced Lateral Drift')}</div>
              </div>
              <div class="eval-pane-std" {t('对标规范：GB/T 44251-2024 · CR-4-05-2026', 'Aligned Standards: GB/T 44251-2024 · CR-4-05-2026')}</div>
            </div>

            <div class="eval-pane" data-eval-pane="disturbance">
              <div class="eval-pane-head">
                <h3 {t('动态扰动耐受与平衡恢复', 'Perturbation Tolerance &amp; Recovery', html=True)}</h3>
                <span class="eval-pane-count" {t('4 / 77 条具身指标 · 5%', '4 / 77 Embodied Metrics · 5%')}</span>
              </div>
              <div class="eval-bar-track"><div class="eval-bar-fill" style="width:10%"></div></div>
              <p class="eval-pane-desc" {t('利用跑台可控带速阶跃突变与可复现冲击施加，精准记录机器人在不同跌倒边界内的恢复时间、调整步数与足底实受冲量。', 'Measures recovery time, recovery steps, and measured impulse under repeatable belt-speed perturbations.')}</p>
              <div class="eval-chip-grid">
                <div class="eval-chip" {t('连续可恢复带速突变最大阈值', 'Max Recoverable Belt Step')}</div>
                <div class="eval-chip" {t('受扰至重回稳态步态恢复时间', 'Steady-State Recovery Time')}</div>
                <div class="eval-chip" {t('平衡重构所需调节支撑步数', 'Recovery Step Count')}</div>
                <div class="eval-chip" {t('测力阵实测地面冲击与水平冲量', 'Measured Ground Impact Impulse')}</div>
              </div>
              <div class="eval-pane-std" {t('对标规范：ISO 18646-5 · NMIT-Disturbance', 'Aligned Standards: ISO 18646-5 · NMIT-Disturbance')}</div>
            </div>
          </div>
        </div>

        <div class="eval-std-strip">
          <span class="eval-std-pill">GB/T 44251-2024</span>
          <span class="eval-std-pill">GB/T 48317.4-2026</span>
          <span class="eval-std-pill">GB/T 38124-2019</span>
          <span class="eval-std-pill">T/CMIF 304</span>
          <span class="eval-std-pill">CR-4-05-2026</span>
          <span class="eval-std-pill">ISO 18646-5</span>
          <span class="eval-std-pill">ISO/TS 25213</span>
          <span class="eval-std-pill">ASTM WK86916</span>
        </div>
      </div>
    </section>
    """


def home_services_html() -> str:
    return f"""
    <section class="section" id="services">
      <div class="wrap">
        <div class="section-head" style="margin-bottom:44px">
          <div>
            <h2 {t('服务', 'Services')}</h2>
            <p {t('面向物理 AI 研发与验证，提供物理真值数据供给与场景化场地实测。', 'Ground-truth data licensing and on-site third-party robot evaluation.')}</p>
          </div>
          <a class="text-link" href="services.html" {t('查看服务详情 →', 'Service Details →')}</a>
        </div>

        <div class="services-duo">
          <article class="svc-card-dark" id="data-service">
            <div>
              <div class="svc-brand-mark">KINEFORCE</div>
              <div class="svc-brand-sub" {t('物理真值数据服务', 'Physics Ground-Truth Data Service')}</div>
              <p {t('提供 50 点动捕、40 块测力阵、AMASS / SMPL 与头部脱敏视频全链路锁帧真值库，支持标准数据库授权与按工况定制采集。', 'Frame-locked 50-marker mocap, 40-plate 6D GRF, SMPL kinematics & head-blurred RGB via licensing or custom capture.')}</p>
              <div class="svc-dark-kpis">
                <div><strong>1,000 Hz</strong><span {t('同步六维测力', 'Synced 6D GRF')}</span></div>
                <div><strong>L1–L4</strong><span {t('全链路严格锁帧', 'Strict QA Lock')}</span></div>
                <div><strong>LeRobot V3</strong><span {t('多格式标准交付', 'Native Packaging')}</span></div>
              </div>
            </div>
            <div style="display:flex;gap:12px;flex-wrap:wrap">
              <a class="btn btn-blue" href="https://kineforce.bsr-robotics.com" target="_blank" rel="noopener" {t('访问 KINEFORCE ↗', 'Open KINEFORCE ↗')}</a>
              <a class="btn btn-ghost-dark" href="#contact" {t('定制采集需求', 'Custom Capture')}</a>
            </div>
          </article>

          <article class="svc-card-lab" id="eval-service">
            <div class="svc-lab-media">
              <img src="assets/zones/level.webp" alt="场景化物理实验基地实测现场">
            </div>
            <div class="svc-lab-body">
              <div>
                <h3 {t('场景化场地第三方评测', 'On-Site Third-Party Evaluation')}</h3>
                <p {t('依托自建 9 大可调物理实验场地，支持步态、续航、能耗、耐久、负载与抗干扰全维度进场实测，输出可追溯的定量评估与回归对比报告。', 'Repeatable on-site testing across 9 reconfigurable zones covering all 6 NMIT domains with traceable reports.')}</p>
              </div>
              <div style="display:flex;align-items:center;gap:18px;flex-wrap:wrap">
                <a class="btn btn-dark" href="#contact" {t('预约场地评测', 'Book Evaluation')}</a>
                <a class="text-link" href="testbed.html" {t('浏览 9 大场地 →', 'View 9 Test Zones →')}</a>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>
    """


def home_cases_html() -> str:
    return f"""
    <section class="section section-subtle" id="cases">
      <div class="wrap">
        <div class="section-head" style="margin-bottom:28px">
          <div>
            <h2 {t('客户案例', 'Customer Case Studies')}</h2>
            <p {t('中国信通院、广州威凯与神源生的行业一线工程落地实证。', 'Proven industrial deployments across CAICT, CVC Testing, and Shenyuansheng.')}</p>
          </div>
          <a class="text-link" href="cases.html" {t('查看完整案例 →', 'Full Case Studies →')}</a>
        </div>

        <div class="case-tabs" role="tablist">
          <button type="button" class="case-tab active" data-case-tab="caict" {t('中国信通院 CAICT · NMDS 工位', 'CAICT · NMDS Data Station')}</button>
          <button type="button" class="case-tab" data-case-tab="cvc" {t('广州威凯 CVC · LRTS 检测系统', 'CVC Testing · LRTS System')}</button>
          <button type="button" class="case-tab" data-case-tab="nbit" {t('神源生 NBIT · 六维力传感协同', 'Shenyuansheng NBIT · 6D Force Synergy')}</button>
        </div>

        <div class="case-pane active" data-case-pane="caict">
          <div class="case-info">
            <div class="case-client" {t('中国信息通信研究院', 'CAICT')}</div>
            <h3 {t('NMDS 具身操作数据工位', 'NMDS Manipulation Data Station')}</h3>
            <p {t('以力为测量底座、采集即标注。随板集成高频对象侧六维力与状态传感工位，实时规则质检并原生导出 LeRobot V3 训练资产。', 'Force-grounded manipulation station with synchronized object-side 6D force and state sensors, real-time QA labeling, and native LeRobot V3 export.')}</p>
            <div class="case-stats">
              <div><strong>1,000 Hz</strong><span {t('对象六维力', 'Object 6D Force')}</span></div>
              <div><strong>100 Hz</strong><span {t('状态传感触发', 'State Sensing')}</span></div>
              <div><strong>LeRobot V3</strong><span {t('采集即导出', 'Native Export')}</span></div>
            </div>
            <div class="case-cta">
              <a class="text-link" href="cases.html#caict" {t('查看信通院案例详情 →', 'Read CAICT Story →')}</a>
            </div>
          </div>

          <div>
            <div class="case-media-box is-contain" id="nmdsStageBox">
              <img id="nmdsStageImg" src="assets/nmds/nmds_0.png" alt="NMDS 采集与回放软件界面">
            </div>
            <div class="nmds-gallery-bar">
              <button type="button" class="active" data-nmds-src="assets/nmds/nmds_0.png" data-blend="0" {t('采集回放界面', 'Capture &amp; Replay UI', html=True)}</button>
              <button type="button" data-nmds-src="assets/nmds/nmds_3.png" data-blend="1" {t('01 · 类型板', '01 · Type Board')}</button>
              <button type="button" data-nmds-src="assets/nmds/nmds_2.png" data-blend="1" {t('02 · 场景板', '02 · Scenario Board')}</button>
              <button type="button" data-nmds-src="assets/nmds/nmds_1.png" data-blend="1" {t('03 · 原位载体', '03 · In-Situ Rigs')}</button>
            </div>
          </div>
        </div>

        <div class="case-pane" data-case-pane="cvc">
          <div class="case-info">
            <div class="case-client" {t('广州威凯检测技术有限公司（CVC）', 'CVC Testing Technology')}</div>
            <h3 {t('腿式机器人性能检测系统（LRTS）', 'Legged Robot Testing System (LRTS)')}</h3>
            <p {t('交付软硬件一体化 LRTS 整套测试平台，融合可调物理地形、高频测力阵列、光学动捕与 NMIT 评测软件，直接支撑第三方权威认证检测。', 'Turnkey LRTS integrating reconfigurable terrains, 6D force plates, optical mocap, and NMIT software for authoritative third-party certification.')}</p>
            <div class="case-stats">
              <div><strong {t('9 大工况', '9 Zones')}</strong><span {t('可调物理地形', 'Modular Terrains')}</span></div>
              <div><strong {t('40 块阵', '40 Plates')}</strong><span {t('1,000 Hz 测力', '1,000 Hz 6D GRF')}</span></div>
              <div><strong>NMIT</strong><span {t('权威认证软件', 'Certification Suite')}</span></div>
            </div>
            <div class="case-cta">
              <a class="text-link" href="cases.html#cvc" {t('查看广州威凯案例详情 →', 'Read CVC Story →')}</a>
            </div>
          </div>

          <div>
            <div class="case-media-box">
              <img src="assets/lrts_3.png" alt="广州威凯交付：LRTS 腿式机器人性能检测系统软件界面">
            </div>
          </div>
        </div>

        <div class="case-pane" data-case-pane="nbit">
          <div class="case-info">
            <div class="case-client" {t('神源生（NBIT）', 'Shenyuansheng (NBIT)')}</div>
            <h3 {t('高精度六维力传感联合验证', 'High-Precision 6D Force Synergy')}</h3>
            <p {t('协同打通高精度六维力传感与地面反力及灵巧操作交互力的真值校准链路，在微牛/毫牛级动态响应下验证底层力觉测量一致度。', 'Deep engineering partnership connecting precision 6-axis transducers with ground and manipulation force calibration across dynamic contact phases.')}</p>
            <div class="case-stats">
              <div><strong>6-Axis</strong><span {t('全维力矩耦合', 'Full Wrench Lock')}</span></div>
              <div><strong>≤0.3% F.S.</strong><span {t('反力测量精度', 'Force Accuracy')}</span></div>
              <div><strong {t('≤1 ms', '≤1 ms')}</strong><span {t('多端硬件同步', 'Hardware Sync')}</span></div>
            </div>
            <div class="case-cta">
              <a class="text-link" href="cases.html#nbit" {t('查看神源生案例详情 →', 'Read NBIT Story →')}</a>
            </div>
          </div>

          <div>
            <div class="case-media-box">
              <img src="assets/shot_2.webp" alt="神源生 NBIT 六维力传感与多模态反力检测协同">
            </div>
          </div>
        </div>
      </div>
    </section>
    """


def home_solutions_html() -> str:
    return f"""
    <section class="section" id="solutions">
      <div class="wrap">
        <div class="section-head" style="margin-bottom:44px">
          <div>
            <h2 {t('系统方案', 'Turnkey Systems')}</h2>
            <p {t('面向检测机构、数据工厂与整机厂的软硬件一体化交钥匙交付。', 'Turnkey hardware-software systems for certification labs, data factories & OEMs.')}</p>
          </div>
          <a class="text-link" href="solutions.html" {t('查看完整规格与交付形式 →', 'Full Specs & Delivery →')}</a>
        </div>

        <div class="solutions-duo">
          <article class="sol-card">
            <div class="sol-media">
              <img src="assets/zones/lift.webp" alt="LRTS 腿式机器人性能检测系统">
            </div>
            <div class="sol-body">
              <h3 {t('腿式机器人性能检测系统（LRTS）', 'Legged Robot Testing System (LRTS)')}</h3>
              <p {t('集成可调物理地形、测力阵列、光学动捕与 NMIT 评价软件。', 'Adjustable terrains, 6D force plates, optical mocap & NMIT software.')}</p>
              <div class="sol-foot">
                <div class="sol-kpis">
                  <div><strong>1,000 Hz</strong><span {t('地面六维测力', '6D Ground Force')}</span></div>
                  <div><strong {t('46 台', '46 Cams')}</strong><span {t('高速红外动捕', 'Optical Mocap')}</span></div>
                  <div><strong>±0.05 mm</strong><span {t('空间定位精度', 'Tracking Precision')}</span></div>
                </div>
                <div class="sol-link">
                  <a class="text-link" href="solutions.html#specs" {t('查看 LRTS 详细参数 →', 'LRTS Specifications →')}</a>
                </div>
              </div>
            </div>
          </article>

          <article class="sol-card">
            <div class="sol-media is-padded">
              <img class="is-multiply" src="assets/nmds/nmds_1.png" alt="NMDS 灵巧操作力交互数采与评测系统">
            </div>
            <div class="sol-body">
              <h3 {t('灵巧操作力交互数采与评测系统（NMDS）', 'Dexterous Manipulation System (NMDS)')}</h3>
              <p {t('集成对象侧六维力与状态传感、规则引擎打标与 LeRobot V3 导出。', 'Object-side 6D force & state sensors with real-time QA and LeRobot V3 export.')}</p>
              <div class="sol-foot">
                <div class="sol-kpis">
                  <div><strong>1,000 Hz</strong><span {t('对象侧六维力', 'Object 6D Force')}</span></div>
                  <div><strong>100 Hz</strong><span {t('状态与规则打标', 'State Auto-QA')}</span></div>
                  <div><strong>LeRobot V3</strong><span {t('原生格式导出', 'Native Format')}</span></div>
                </div>
                <div class="sol-link">
                  <a class="text-link" href="solutions.html#specs" {t('查看 NMDS 详细参数 →', 'NMDS Specifications →')}</a>
                </div>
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
          <div class="about-media">
            <img src="assets/about.webp" alt="南京佰赛睿智能科技有限公司实验环境">
          </div>
          <div class="about-copy">
            <h2 {t('关于佰赛睿', 'About BSR Intelligence')}</h2>
            <p {t('南京佰赛睿智能科技有限公司由<strong>国际仿生科学院院士</strong>领衔创办，依托二十余年运动力学与高频六维反力检测积累，打造软硬件一体化具身智能真值数采与评测底座。', 'Founded by an <strong>Academician of the International Academy of Bionics</strong>, BSR builds hardware-software ground-truth capture and benchmarking platforms backed by 20+ years in biomechanics.', html=True)}</p>
            <div class="about-kpis">
              <div><strong {t('20+ 年', '20+ Yrs')}</strong><span {t('运动力学积淀', 'Biomechanics R&D')}</span></div>
              <div><strong {t('全栈自研', 'Full-Stack')}</strong><span {t('软硬件一体化', 'HW & SW Delivery')}</span></div>
              <div><strong {t('标准共建', 'Open Specs')}</strong><span {t('AMASS / LeRobot V3', 'AMASS / LeRobot V3')}</span></div>
            </div>
            <div style="margin-top:26px">
              <a class="text-link" href="about.html" {t('深入了解佰赛睿与核心团队 →', 'Explore Company & Heritage →')}</a>
            </div>
          </div>
        </div>
      </div>
    </section>
    """


def build_all():
    # 1. HOME PAGE (index.html — Complete Scrollable Flagship, Top Nav Anchors All Sections)
    home_main = f"""
    {fullbleed_hero_html()}
    {home_pipeline_html()}
    {home_evaluation_html()}
    {home_services_html()}
    {home_cases_html()}
    {home_solutions_html()}
    {home_about_html()}
    {render_inline_contact()}
    """
    render_page("index.html", "home", "佰赛睿", "BSR", home_main, use_fullbleed_hero=True)

    # 2. TESTBED PAGE (testbed.html)
    testbed_main = f"""
    {fullbleed_hero_html()}
    <section class="section" id="terrains">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 {t('9 大可调物理地形', '9 Reconfigurable Terrains')}</h2>
          </div>
        </div>
        <div class="grid-3">
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/level.webp" alt="01 平面场地"></div>
            <div class="zone-body">
              <h3 {t('平面场地', 'Level Ground')}</h3>
              <p {t('40 块十字测力阵列，同步捕捉直行、转向与横移全身动捕与足底反力。', '40-plate cross array capturing 1,000 Hz straight and turning gait kinetics.')}</p>
              <div class="zone-spec" {t('40 块 · 400×400 mm · 1,000 Hz / 200 Hz', '40 plates · 400×400 mm · 1,000 Hz / 200 Hz')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/ramp.webp" alt="02 倾角可调式斜坡运动性能测试系统"></div>
            <div class="zone-body">
              <h3 {t('倾角可调式斜坡', 'Adjustable Slope')}</h3>
              <p {t('3000×2000 mm 坡面与过渡平台，居中布置 2×6 六维测力阵列。', '3000×2000 mm slope deck with centered 2×6 6D force array.')}</p>
              <div class="zone-spec" {t('坡角 0°~30°（≤0.2°）· 12 块 500×500 mm · 500 kg', '0°–30° (≤0.2°) · 12 plates 500×500 mm · 500 kg')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/stairs.webp" alt="03 踏步高度可调式楼梯运动性能测试系统"></div>
            <div class="zone-body">
              <h3 {t('踏步高度可调式楼梯', 'Adjustable Stairs')}</h3>
              <p {t('9 级有效台阶与顶部过渡平台，每级嵌入 2 块六维测力板。', '9 actuated steps + top landing with 18 embedded force plates.')}</p>
              <div class="zone-spec" {t('踏高 80~200 mm（≤1 mm）· 18 块 400×400 mm · 500 kg', '80–200 mm (≤1 mm) · 18 plates 400×400 mm · 500 kg')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/a_frame.webp" alt="04 横向地形可调式运动性能测试系统（A型）"></div>
            <div class="zone-body">
              <h3 {t('横向地形（A 型脊线）', 'Transverse A-Frame')}</h3>
              <p {t('2×6 模块阵列对称抬升构成脊线坡面，考核侧倾落脚均衡。', 'Symmetrical outward ridge built from 2×6 tiltable modules.')}</p>
              <div class="zone-spec" {t('倾角 -15°~+15°（≤0.2°）· 500×500 mm · 500 kg', '±15° (≤0.2°) · A/V auto-switch · 500 kg/module')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/v_channel.webp" alt="05 横向地形可调式运动性能测试系统（V型）"></div>
            <div class="zone-body">
              <h3 {t('横向地形（V 型谷道）', 'Transverse V-Channel')}</h3>
              <p {t('与 A 型一键自动切换，两侧抬升测量内倾坡面协调与滑移。', 'Auto-switched inward valley corridor with split 6D sensing.')}</p>
              <div class="zone-spec" {t('倾角 -15°~+15° · 2×6 模块 500×500 mm · 500 kg', '±15° · 2×6 500×500 mm modules · 500 kg/module')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/m_wave.webp" alt="06 纵向地形可调式运动性能测试系统（M型）"></div>
            <div class="zone-body">
              <h3 {t('纵向地形（M 型波浪）', 'Longitudinal M-Wave')}</h3>
              <p {t('6 段测力阵交替倾角构成连续三峰波浪路面，考核越峰稳态。', '6 longitudinal tiltable segments forming a triple-peak wave.')}</p>
              <div class="zone-spec" {t('倾角 -15°~+15°（≤0.2°）· 6 段 2×6 阵列 · 500 kg', 'Pitch ±15° (≤0.2°) · M/Stepped switch · 500 kg/module')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/stepped.webp" alt="07 纵向地形可调式运动性能测试系统（阶梯型）"></div>
            <div class="zone-body">
              <h3 {t('纵向地形（错落阶梯）', 'Longitudinal Stepped')}</h3>
              <p {t('与 M 型一键切换水平多级阶梯，6 段独立升降模拟非结构地面。', 'Auto-switched 6-stage level stepped array for uneven ground.')}</p>
              <div class="zone-spec" {t('行程 ≥88 mm（≤1 mm）· 500×500 mm · 500 kg', 'Stroke ≥88 mm (≤1 mm) · 500×500 mm · 500 kg/module')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/treadmill.webp" alt="08 测力跑台"></div>
            <div class="zone-body">
              <h3 {t('测力跑台', 'Force Treadmill')}</h3>
              <p {t('持续采集长时走跑步态，支持续航、CoT 能耗、耐久与扰动测试。', 'Continuous gait kinetics for endurance, CoT & perturbation trials.')}</p>
              <div class="zone-spec" {t('连续走跑测力 · CoT 与长时耐久评估', 'Continuous GRF · CoT & endurance evaluation')}</div>
            </div>
          </div>
          <div class="card zone-card">
            <div class="zone-media"><img src="assets/zones/lift.webp" alt="09 升降台（可调攀越）"></div>
            <div class="zone-body">
              <h3 {t('升降台（可调攀越）', 'Adjustable Lift Platform')}</h3>
              <p {t('双伺服电动缸精确调节攀越高度，验证高台攀越与安全恢复。', 'Dual-servo lift with pneumatic lock for high-step recovery.')}</p>
              <div class="zone-spec" {t('双伺服电动缸 · 上下限位 · 气动机械锁', 'Dual servo actuators · Limit switches · Pneumatic lock')}</div>
            </div>
          </div>
        </div>
      </div>
    </section>
    <section class="section section-subtle" id="hardware">
      <div class="wrap">
        <div class="grid-3">
          <div class="card"><div><h3 {t('1,000 Hz 地面六维测力阵列', '1,000 Hz 6D Force Plates')}</h3><p {t('40 块嵌入式测力板 · 量程 2,500/2,500/5,000 N · 精度 ≤0.3% F.S.', '40 plates · 2,500/2,500/5,000 N · Accuracy ≤0.3% F.S.')}</p></div></div>
          <div class="card"><div><h3 {t('200 Hz 光学动捕阵列', '200 Hz Optical Mocap')}</h3><p {t('46 台高速红外动捕相机环绕覆盖，空间定位精度 ±0.05 mm。', '46 high-speed IR cameras with ±0.05 mm spatial precision.')}</p></div></div>
          <div class="card"><div><h3 {t('≤ 1 ms 硬件触发同步', '≤ 1 ms Hardware Sync')}</h3><p {t('测力、动捕、过程视频与机器人状态总线统一硬件时间锁帧。', 'Force, mocap, RGB & robot bus locked on one clock.')}</p></div></div>
        </div>
      </div>
    </section>
    {render_inline_contact()}
    """
    render_page("testbed.html", "testbed", "实验底座 · 佰赛睿", "Testbed · BSR", testbed_main, use_fullbleed_hero=True)

    # 3. PIPELINE PAGE (pipeline.html)
    pipeline_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('高质量数据管线', 'High-Quality Data Pipeline')}</h1>
        <p class="lead" {t('端到端自动化处理、六维物理质量体系、五层数据交付与 RUN-123 实时回放。', '6-stage processing, 6 physics QA pillars, 5 standardized layers, and RUN-123 live sync replay.')}</p>
      </div>
    </section>
    {pipeline_section_html()}
    {render_inline_contact()}
    """
    render_page("pipeline.html", "pipeline", "数据管线 · 佰赛睿", "Pipeline · BSR", pipeline_main)

    # 4. EVALUATION PAGE (evaluation.html)
    eval_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('系统性定量性能评价体系', 'Systematic Performance Evaluation')}</h1>
        <p class="lead" {t('对齐国内外行业规范，融合 NMIT 141 项指标与 12 套分析模板。', 'Standards-aligned evaluation with 141 NMIT metrics and 12 analysis templates.')}</p>
      </div>
    </section>
    {evaluation_section_html()}
    {render_inline_contact()}
    """
    render_page("evaluation.html", "evaluation", "评价体系 · 佰赛睿", "Evaluation · BSR", eval_main)

    # 5. SERVICES PAGE (services.html)
    services_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('数据服务与评测服务', 'Data &amp; Evaluation Services', html=True)}</h1>
        <p class="lead" {t('提供 KINEFORCE 物理真值数据授权定制与场景化场地第三方评测服务。', 'KINEFORCE ground-truth datasets and on-site third-party robot evaluation.')}</p>
      </div>
    </section>
    {services_section_html()}
    <section class="section">
      <div class="wrap">
        {replay_widget_html()}
      </div>
    </section>
    {render_inline_contact()}
    """
    render_page("services.html", "services", "服务 · 佰赛睿", "Services · BSR", services_main)

    # 6. SOLUTIONS PAGE (solutions.html)
    solutions_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('LRTS 与 NMDS 系统方案', 'LRTS &amp; NMDS Solutions', html=True)}</h1>
        <p class="lead" {t('覆盖腿式机器人运动检测与灵巧操作数采评测的交钥匙方案。', 'Turnkey hardware-software systems for legged locomotion and manipulation.')}</p>
      </div>
    </section>
    {solutions_section_html()}
    {render_inline_contact()}
    """
    render_page("solutions.html", "solutions", "方案 · 佰赛睿", "Solutions · BSR", solutions_main)

    # 7. CUSTOMER CASES PAGE (cases.html)
    cases_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('客户案例', 'Customer Case Studies')}</h1>
        <p class="lead" {t('中国信通院 NMDS 工位、广州威凯 LRTS 系统与神源生 NBIT 六维力协同。', 'CAICT NMDS Station, CVC Testing LRTS System, and Shenyuansheng NBIT 6D Force Synergy.')}</p>
        <div class="sub-nav-pills">
          <a href="#caict" {t('中国信通院', 'CAICT')}</a>
          <a href="#cvc" {t('广州威凯', 'CVC Testing')}</a>
          <a href="#nbit" {t('神源生 NBIT', 'Shenyuansheng NBIT')}</a>
        </div>
      </div>
    </section>
    {cases_section_html(compact=False)}
    {render_inline_contact()}
    """
    render_page("cases.html", "cases", "客户案例 · 佰赛睿", "Customers · BSR", cases_main)

    # 8. ABOUT PAGE (about.html)
    about_main = f"""
    <section class="page-hero">
      <div class="wrap">
        <h1 {t('南京佰赛睿智能科技有限公司', 'Nanjing BSR Intelligence Technology Co., Ltd.')}</h1>
        <p class="lead" {t('专注于物理 AI 真值数据供给与机器人客观性能评测。', 'Physics-grounded data and objective evaluation for Physical AI.')}</p>
      </div>
    </section>

    <section class="section" id="company">
      <div class="wrap">
        <div class="split">
          <div>
            <h2 {t('国际仿生科学院院士领衔', 'Led by an International Academy of Bionics Academician')}</h2>
            <p style="margin-top:16px;font-size:15.5px;color:var(--ink-2);line-height:1.75" {t('由<strong>国际仿生科学院院士</strong>领衔创办，汇聚机械力学、仿生学、机器人与人工智能领域研发人才。', 'Founded by an <strong>Academician of the International Academy of Bionics</strong>, uniting experts in mechanics, bionics, robotics, and AI.', html=True)}</p>
            <p style="margin-top:14px;font-size:15.5px;color:var(--muted);line-height:1.75" {t('依托二十余年运动力学与反力检测积累，构建软硬件一体化真值数采与评测体系，打通具身运动与操作闭环。', 'Backed by 20+ years in biomechanics and reaction-force sensing, BSR delivers integrated hardware-software platforms for embodied locomotion and manipulation.')}</p>
          </div>
          <div class="split-media">
            <img src="assets/about.webp" alt="南京佰赛睿智能科技有限公司实验环境">
          </div>
        </div>
      </div>
    </section>

    <section class="section section-subtle" id="heritage">
      <div class="wrap">
        <div class="grid-3">
          <div class="card"><div><h3 {t('二十余年运动力学积淀', '20+ Years in Biomechanics')}</h3><p {t('深耕高频六维地面反力检测与运动神经调控，夯实底层传感精度。', 'Decades of expertise in 6D force sensing and biomechanics modeling.')}</p></div></div>
          <div class="card"><div><h3 {t('全栈软硬件一体化', 'Full-Stack Delivery')}</h3><p {t('自主掌握可调物理地形、测力阵列、NMDS 工位与 NMIT 评测软件。', 'In-house mastery of adjustable terrains, force plates, NMDS & NMIT software.')}</p></div></div>
          <div class="card"><div><h3 {t('开放兼容与标准共建', 'Open Ecosystem &amp; Standards', html=True)}</h3><p {t('兼容 AMASS / SMPL / LeRobot V3，携手权威机构共推行业规范落地。', 'Native AMASS, SMPL & LeRobot V3 support alongside national standard bodies.')}</p></div></div>
        </div>
      </div>
    </section>

    {render_inline_contact()}
    """
    render_page("about.html", "about", "关于我们 · 佰赛睿", "About · BSR", about_main)


if __name__ == "__main__":
    build_all()
