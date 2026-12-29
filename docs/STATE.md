# STATE — bsr-normbot-web（佰赛睿官网前端正式仓）

- **最新进展（2026-12-29 16:51）**：
  - 已从三维与页面联动目录 `D:\Workspace\bsr\lrdt-3d-and-web\bsr_web_LRDT` 完整同步最新 LRDT v6 官网页面、构建脚本 `build_v3.py` 及全部 48 项 WebGL 三维与高清 WebP 资产。
  - 阿里云 ECS 正式服（`https://bsr-robotics.com`、`https://www.bsr-robotics.com`）已发布上线并通过 HTTP 200、字节一致性、工信部备案号（`苏ICP备2026107241号-1`）及 `kineforce.bsr-robotics.com` 回归校验。
- **核心产物路径**：
  - 7 大静态页面：`index.html`、`testbed.html`、`pipeline.html`、`evaluation.html`、`services.html`、`about.html`、`nmds.html`（及跳转页 `replay.html`）
  - 实时 3D 核心资产：`assets/hero3d.js`、`assets/lab_model.glb`、`assets/room.webp`、`assets/zones/*.webp`
  - 上游 3D 母本与发版工具：`D:\Workspace\bsr\lrdt-3d-and-web\BSR_LRDT_Blender_Project\` 与 `.agents/skills/bsr-site-ops/scripts/bsr_release.py`
- **已拍板决定**：
  - 三维场景以 Blender 5.2 母本为唯一事实源，导出 Gzip 压缩 `lab_model.glb` 并自动注入 `?v=<md5_8>` 防缓存哈希。
  - 页脚右下角固定挂载工信部备案号与 `beian.miit.gov.cn` 外链；大体积归档统一隔离于 `_media/`（不进 Git）。
- **下一步**：
  - 公安联网备案通过后补充备案图标与编号至 `build_v3.py` 页脚模板及 `sites.json` 门禁；NMDS 详情内容定稿后开放下半页板块。
